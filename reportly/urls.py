from django.contrib import admin
from django.urls import path

from reports.views import create_report, report_detail

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/reports/new/", create_report, name="create_report"),
    path("api/reports/<int:report_id>/", report_detail, name="report_detail"),
]
