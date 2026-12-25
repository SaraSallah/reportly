from unittest.mock import patch

import requests
from django.test import TestCase

from reports.models import Report, ReportStatus
from reports.tasks import generate_report

API_GET = "reports.clients.exchange_rate.requests.get"


class CreateReportTests(TestCase):
    @patch("reports.views.generate_report.delay")
    def test_valid_topic_is_normalised_and_queued(self, delay):
        response = self.client.get("/api/reports/new/", {"topic": " EUR-gbp "})

        self.assertEqual(response.status_code, 200)
        report = Report.objects.get()
        self.assertEqual(report.topic, "eur-gbp")
        delay.assert_called_once_with(report.id)

    @patch("reports.views.generate_report.delay")
    def test_topic_defaults_to_usd_egp(self, delay):
        self.client.get("/api/reports/new/")
        self.assertEqual(Report.objects.get().topic, "usd-egp")

    @patch("reports.views.generate_report.delay")
    def test_invalid_topics_are_rejected(self, delay):
        for topic in ("", "usd", "usdegp", "us-egp", "usd-egp-eur", "usd-usd", "../-abc"):
            with self.subTest(topic=topic):
                response = self.client.get("/api/reports/new/", {"topic": topic})
                self.assertEqual(response.status_code, 400)
                self.assertIn("error", response.json())
        self.assertFalse(Report.objects.exists())
        delay.assert_not_called()


class ReportDetailTests(TestCase):
    def test_returns_report(self):
        report = Report.objects.create(topic="usd-egp")
        response = self.client.get(f"/api/reports/{report.id}/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["topic"], "usd-egp")

    def test_missing_report_returns_404(self):
        self.assertEqual(self.client.get("/api/reports/999/").status_code, 404)


class GenerateReportTests(TestCase):
    def run_report(self, topic, **mock_options):
        report = Report.objects.create(topic=topic)
        with patch(API_GET, **mock_options) as get:
            generate_report(report.id)
        report.refresh_from_db()
        return report, get

    def test_uses_requested_currencies(self):
        report, get = self.run_report(
            "eur-gbp",
            **{"return_value.json.return_value": {
                "result": "success", "rates": {"GBP": 0.85},
            }},
        )

        self.assertTrue(get.call_args.args[0].endswith("/EUR"))
        self.assertEqual(report.status, ReportStatus.DONE)
        self.assertEqual(report.result, "EUR to GBP exchange rate: 0.85")

    def test_unknown_currencies_fail(self):
        cases = {
            "zzz-egp": {"result": "error", "error-type": "unsupported-code"},
            "usd-zzz": {"result": "success", "rates": {"EGP": 50}},
        }
        for topic, data in cases.items():
            with self.subTest(topic=topic):
                report, _ = self.run_report(
                    topic, **{"return_value.json.return_value": data},
                )
                self.assertEqual(report.status, ReportStatus.FAILED)
                self.assertIn("ZZZ", report.result)

    def test_network_error_fails(self):
        report, _ = self.run_report(
            "usd-egp", side_effect=requests.ConnectionError("offline"),
        )
        self.assertEqual(report.status, ReportStatus.FAILED)
