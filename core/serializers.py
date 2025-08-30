from rest_framework import serializers
from .models import Court, Judge, Clerk, LawFirm, Lawyer, Litigant
from .models import Case, CaseParty
from .models import Hearing
from .models import Document
from .models import Ruling
from .models import Notification
from .models import WorkflowEvent

class NotificationSerializer(serializers.ModelSerializer):
    case = serializers.StringRelatedField()
    class Meta:
        model = Notification
        fields = ['notification_id', 'recipient_type', 'recipient_id', 'case', 'title', 'message', 'read_status', 'created_at']

class CourtSerializer(serializers.ModelSerializer):
    class Meta:
        model = Court
        fields = ['court_id', 'name', 'level', 'jurisdiction', 'address', 'contact_info', 'created_at', 'updated_at']

    def validate(self, data):
        if Court.objects.filter(name=data['name']).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError({'name': 'Court name must be unique.'})
        if Court.objects.filter(jurisdiction=data['jurisdiction']).exclude(pk=self.instance.pk if self.instance else None).exists():
            raise serializers.ValidationError({'jurisdiction': 'Jurisdiction must be unique.'})
        return data

class JudgeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Judge
        fields = '__all__'

class ClerkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clerk
        fields = '__all__'

class LawFirmSerializer(serializers.ModelSerializer):
    class Meta:
        model = LawFirm
        fields = '__all__'

class LawyerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lawyer
        fields = '__all__'

class LitigantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Litigant
        fields = '__all__'

class CasePartySerializer(serializers.ModelSerializer):
    lawyer = serializers.StringRelatedField()
    class Meta:
        model = CaseParty
        fields = ['id', 'party_type', 'party_name', 'lawyer']

class CaseSerializer(serializers.ModelSerializer):
    parties = CasePartySerializer(many=True, read_only=True)
    court = serializers.StringRelatedField()
    judge = serializers.StringRelatedField()
    class Meta:
        model = Case
        fields = ['case_id', 'title', 'description', 'status', 'court', 'judge', 'created_at', 'updated_at', 'parties']
    
class HearingSerializer(serializers.ModelSerializer):
    case = serializers.StringRelatedField()
    judge = serializers.StringRelatedField()
    class Meta:
        model = Hearing
        fields = ['hearing_id', 'case', 'judge', 'date_time', 'courtroom', 'created_at', 'updated_at']

class DocumentSerializer(serializers.ModelSerializer):
    uploaded_by = serializers.StringRelatedField()
    case = serializers.StringRelatedField()
    class Meta:
        model = Document
        fields = ['document_id', 'case', 'uploaded_by', 'document_type', 'file', 'version', 'created_at']

class RulingSerializer(serializers.ModelSerializer):
    judge = serializers.StringRelatedField()
    case = serializers.StringRelatedField()
    class Meta:
        model = Ruling
        fields = ['ruling_id', 'case', 'judge', 'ruling_text', 'decision_date']

    class PublicCaseSerializer(serializers.ModelSerializer):
        next_hearing = serializers.SerializerMethodField()
        published_judgment = serializers.SerializerMethodField()
        class Meta:
            model = Case
            fields = ['case_id', 'title', 'status', 'next_hearing', 'published_judgment']

        def get_next_hearing(self, obj):
            hearing = obj.hearings.order_by('date_time').first()
            return hearing.date_time if hearing else None

        def get_published_judgment(self, obj):
            ruling = obj.rulings.order_by('-decision_date').first()
            return ruling.ruling_text if ruling else None

    class PublicRulingSerializer(serializers.ModelSerializer):
        case_id = serializers.CharField(source='case.case_id')
        class Meta:
            model = Ruling
            fields = ['ruling_id', 'case_id', 'ruling_text', 'decision_date']

class WorkflowEventSerializer(serializers.ModelSerializer):
    case = serializers.StringRelatedField()
    class Meta:
        model = WorkflowEvent
        fields = ['event_id', 'case', 'trigger', 'action_taken', 'executed_at']
