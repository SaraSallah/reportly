from datetime import datetime, timezone as dt_timezone

from celery import shared_task
from django.utils import timezone

from client.currencies import (
    get_currency_rates_for_base,
    get_daily_currency_rates,
)
from reports.models import Currency, CurrencyCode, Report, ReportStatus


def _save_currency_rates(data):
    if not data:
        raise Exception("Failed to fetch currency rates")

    base_code = data["base_code"]
    rates = data["rates"]

    day = datetime.fromtimestamp(
        data["time_last_update_unix"],
        tz=dt_timezone.utc,
    ).date()

    currency, created = Currency.objects.update_or_create(
        base_code=base_code,
        day=day,
        defaults={"rates": rates},
    )

    action = "created" if created else "updated"

    print(f"Currency rates for {base_code} on {day} {action} successfully.")

    return currency.id


@shared_task
def fetch_daily_currency_rates():
    data = get_daily_currency_rates()
    return _save_currency_rates(data)


@shared_task
def fetch_currency_rates_per_code(base_code):
    data = get_currency_rates_for_base(base_code)
    return _save_currency_rates(data)

@shared_task
def generate_reports():
    today = timezone.localdate()
    
    report, _ = Report.objects.get_or_create(
        day=today,
        defaults={"status": ReportStatus.PENDING},
    )
    
    if report.status == ReportStatus.COMPLETED:
        print(f"Report for {today} already exists and is completed.")
        return report.id
    
    try:
        currency = Currency.objects.filter(
            base_code=CurrencyCode.USD, 
            day=today
            ).first()
        
        if currency is None:
            currency_id = fetch_daily_currency_rates()
            currency = Currency.objects.get(pk=currency_id)
            
        report.currency = currency
        report.status = ReportStatus.COMPLETED
        report.save(update_fields=["currency", "status"])

        return report.id
    
    except Exception:
        report.status = ReportStatus.FAILED
        report.save(update_fields=["status"])
        raise