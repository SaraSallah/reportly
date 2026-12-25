from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from reports.models import Report
from reports.serializers import serialize_report
from reports.tasks import generate_report
from reports.validators import parse_currency_pair


def create_report(request):
    try:
        base, target = parse_currency_pair(request.GET.get("topic", "usd-egp"))
    except ValueError as e:
        return JsonResponse({"error": str(e)}, status=400)

    report = Report.objects.create(topic=f"{base}-{target}".lower())
    generate_report.delay(report.id)
    return JsonResponse(serialize_report(report))


def report_detail(request, report_id):
    report = get_object_or_404(Report, id=report_id)
    return JsonResponse(serialize_report(report))
