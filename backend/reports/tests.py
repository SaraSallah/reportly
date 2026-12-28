from unittest.mock import patch

from django.test import TestCase
from django.utils import timezone

from reports.models import Report, ReportStatus
from reports.services import request_today_report


@patch("reports.services.generate_reports.delay")
class RequestTodayReportTests(TestCase):
    def create_report(self, status):
        return Report.objects.create(day=timezone.localdate(), status=status)

    def test_new_report_is_queued(self, delay):
        report, created = request_today_report()

        self.assertTrue(created)
        self.assertEqual(report.status, ReportStatus.PENDING)
        delay.assert_called_once_with()

    def test_failed_report_is_queued_again(self, delay):
        self.create_report(ReportStatus.FAILED)

        report, created = request_today_report()

        self.assertFalse(created)
        self.assertEqual(report.status, ReportStatus.PENDING)
        delay.assert_called_once_with()

    def test_pending_or_completed_report_is_not_queued_again(self, delay):
        report = self.create_report(ReportStatus.PENDING)
        request_today_report()

        report.status = ReportStatus.COMPLETED
        report.save()
        request_today_report()

        delay.assert_not_called()
