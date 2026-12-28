from reports.models import Report, ReportStatus
from rest_framework import serializers

class ReportGenerateSerializer(serializers.ModelSerializer):
    message = serializers.SerializerMethodField()
    class Meta:
        model = Report
        fields = ['id', 'day', 'status', 'message']
    
    def get_message(self, obj):
        messages = {
            ReportStatus.PENDING: 'Report generation is in progress.',
            ReportStatus.COMPLETED: 'Report generation is completed.',
            ReportStatus.FAILED: 'Report generation has failed.',
        }
        return messages.get(obj.status, 'Unknown status.')
        
class ReportSerializer(serializers.ModelSerializer):
    currency = serializers.CharField(source='currency.base_code', read_only=True, allow_null=True)
    rates = serializers.JSONField(source='currency.rates', read_only=True, allow_null=True)
    
    class Meta:
        model = Report
        fields = ['id', 'day', 'status', 'currency', 'rates']
    