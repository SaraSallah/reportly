from django.contrib import admin

from reports.models import Currency, Report

# Register your models here.
@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ('base_code', 'day', 'created_at')
    search_fields = ('base_code', 'day')
    list_filter = ('base_code', 'day')
    date_hierarchy = 'created_at'
    
    

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('day', 'status', 'currency')
    search_fields = ('day', 'status', 'currency__base_code')
    list_filter = ('status', 'currency__base_code')
    date_hierarchy = 'day'