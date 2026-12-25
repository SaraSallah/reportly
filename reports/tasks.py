from celery import shared_task

from reports.clients.exchange_rate import get_exchange_rate
from reports.models import Report, ReportStatus
from reports.validators import parse_currency_pair


@shared_task
def generate_report(report_id):
    report = Report.objects.get(id=report_id)
    try:
        report.status = ReportStatus.RUNNING
        report.save(update_fields=["status"])

        base, target = parse_currency_pair(report.topic)
        rate = get_exchange_rate(base, target)

        report.result = f"{base} to {target} exchange rate: {rate}"
        report.status = ReportStatus.DONE
        report.save(update_fields=["result", "status"])
        return rate
    except Exception as e:
        report.result = f"Error generating report: {e}"
        report.status = ReportStatus.FAILED
        report.save(update_fields=["result", "status"])
