from django.db import models

# Create your models here.
class CurrencyCode(models.TextChoices):
    USD = 'USD', 'United States Dollar'
    EUR = 'EUR', 'Euro'
    EGP = 'EGP', 'Egyptian Pound'
   
class Currency(models.Model):
    base_code = models.CharField(max_length=3,choices=CurrencyCode.choices,default=CurrencyCode.USD)
    rates = models.JSONField()
    day = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['base_code', 'day'],
                name='unique_currency_base_code_per_day')
        ]
    
    def __str__(self):
        return f"{self.base_code} - {self.day}"

class ReportStatus(models.TextChoices):
    PENDING = 'pending', 'Pending'
    COMPLETED = 'completed', 'Completed'
    FAILED = 'failed', 'Failed'
class Report(models.Model):
    day = models.DateField()
    status = models.CharField(max_length=20, choices=ReportStatus.choices, default=ReportStatus.PENDING)
    currency = models.ForeignKey(
        Currency,
        on_delete=models.PROTECT,
        related_name='reports',
        null=True,
        blank=True,
    )
    