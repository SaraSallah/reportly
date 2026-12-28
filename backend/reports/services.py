from django.utils import timezone

from reports.models import Report, ReportStatus
from reports.tasks import generate_reports


def request_today_report():
    """Get or create today's report and queue its generation if it isn't completed."""
    report, created = Report.objects.get_or_create(
        day=timezone.localdate(),
        defaults={"status": ReportStatus.PENDING},
    )

    if report.status == ReportStatus.COMPLETED:
        return report, created

    # A previously failed report is retried.
    retrying = report.status == ReportStatus.FAILED
    if retrying:
        report.status = ReportStatus.PENDING
        report.save(update_fields=["status"])

    if created or retrying:
        generate_reports.delay()

    return report, created
