from django.utils import timezone
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status

from reports.api.serializers import ReportGenerateSerializer, ReportSerializer
from reports.models import Report, ReportStatus
from reports.services import request_today_report


class GenerateReportView(APIView):
    def post(self, request):
        report, _ = request_today_report()
        # 202: the worker is still generating the report.
        response_status = status.HTTP_200_OK if report.status == ReportStatus.COMPLETED else status.HTTP_202_ACCEPTED

        return Response(ReportGenerateSerializer(report).data, status=response_status)


class GetTodayReportView(APIView):
    def get(self, request):
        try:
            report = Report.objects.select_related("currency").get(
                day=timezone.localdate()
            )
        except Report.DoesNotExist:
            return Response(
                {"message": "Report for today does not exist."}, status=status.HTTP_404_NOT_FOUND
            )

        return Response(ReportSerializer(report).data)
