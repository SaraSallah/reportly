from django.urls import path

from reports.api.views import GenerateReportView, GetTodayReportView

urlpatterns = [
    path("generate/", GenerateReportView.as_view(), name="generate-report"),
    path("today/", GetTodayReportView.as_view(), name="today-report"),
]
