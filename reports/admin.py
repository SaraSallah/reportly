from django.contrib import admin

from reports.models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ("id", "topic", "status", "result", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("topic", "result")
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
