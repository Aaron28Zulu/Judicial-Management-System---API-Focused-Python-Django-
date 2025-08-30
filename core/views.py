from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from .models import Court, Judge, Clerk, LawFirm, Lawyer, Litigant, Case, CaseParty, Hearing, Document, Ruling, Notification, WorkflowEvent
from .serializers import CourtSerializer, JudgeSerializer, ClerkSerializer, LawFirmSerializer, LawyerSerializer, LitigantSerializer, CaseSerializer, CasePartySerializer, HearingSerializer, DocumentSerializer, RulingSerializer, NotificationSerializer, WorkflowEventSerializer
import requests
from rest_framework.parsers import MultiPartParser, FormParser
from django.http import FileResponse
from rest_framework.decorators import action

# Mock LAZ API verification
LAZ_API_URL = 'https://mock-laz-api.com/verify'

def verify_laz(data, entity_type):
	# Simulate external API call
	# In production, use requests.post(LAZ_API_URL, json=data)
	# Here, always return True for demo, or False for specific test cases
	if entity_type == 'lawyer' and data.get('bar_number') == 'INVALID':
		return False
	if entity_type == 'lawfirm' and data.get('registration_number') == 'INVALID':
		return False
	return True

class CourtViewSet(viewsets.ModelViewSet):
	queryset = Court.objects.all()
	serializer_class = CourtSerializer
	authentication_classes = [JWTAuthentication]
	permission_classes = [IsAuthenticated]

class JudgeViewSet(viewsets.ModelViewSet):
	queryset = Judge.objects.all()
	serializer_class = JudgeSerializer
	authentication_classes = [JWTAuthentication]
	permission_classes = [IsAuthenticated]

class ClerkViewSet(viewsets.ModelViewSet):
	queryset = Clerk.objects.all()
	serializer_class = ClerkSerializer
	authentication_classes = [JWTAuthentication]
	permission_classes = [IsAuthenticated]

class LawFirmViewSet(viewsets.ModelViewSet):
	queryset = LawFirm.objects.all()
	serializer_class = LawFirmSerializer
	authentication_classes = [JWTAuthentication]
	permission_classes = [IsAuthenticated]

	def create(self, request, *args, **kwargs):
		data = request.data
		if not verify_laz(data, 'lawfirm'):
			return Response({'error': 'Law Firm verification with LAZ failed.'}, status=status.HTTP_400_BAD_REQUEST)
		return super().create(request, *args, **kwargs)

class LawyerViewSet(viewsets.ModelViewSet):
	queryset = Lawyer.objects.all()
	serializer_class = LawyerSerializer
	authentication_classes = [JWTAuthentication]
	permission_classes = [IsAuthenticated]

	def create(self, request, *args, **kwargs):
		data = request.data
		if not verify_laz(data, 'lawyer'):
			return Response({'error': 'Lawyer verification with LAZ failed.'}, status=status.HTTP_400_BAD_REQUEST)
		return super().create(request, *args, **kwargs)

class LitigantViewSet(viewsets.ModelViewSet):
	queryset = Litigant.objects.all()
	serializer_class = LitigantSerializer
	authentication_classes = [JWTAuthentication]
	permission_classes = [IsAuthenticated]

class CaseViewSet(viewsets.ModelViewSet):
    queryset = Case.objects.all()
    serializer_class = CaseSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        # Lawyers create case with parties
        data = request.data.copy()
        parties_data = data.pop('parties', [])
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        case = serializer.save()
        for party in parties_data:
            CaseParty.objects.create(case=case, **party)
        return Response(self.get_serializer(case).data, status=status.HTTP_201_CREATED)

    def retrieve(self, request, *args, **kwargs):
        case = self.get_object()
        serializer = self.get_serializer(case)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'], url_path='status')
    def update_status(self, request, pk=None):
        case = self.get_object()
        status_value = request.data.get('status')
        if status_value not in dict(Case.STATUS_CHOICES):
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        case.status = status_value
        case.save()
        return Response(self.get_serializer(case).data)

    @action(detail=False, methods=['get'], url_path='list')
    def list_cases(self, request):
        user = request.user
        role = getattr(user, 'role', None)
        if role == 'Lawyer':
            cases = Case.objects.filter(parties__lawyer__id=user.id).distinct()
        elif role == 'Judge':
            cases = Case.objects.filter(judge__id=user.id)
        elif role == 'Clerk':
            cases = Case.objects.all()
        else:
            cases = Case.objects.none()
        serializer = self.get_serializer(cases, many=True)
        return Response(serializer.data)

class HearingViewSet(viewsets.ModelViewSet):
    queryset = Hearing.objects.all()
    serializer_class = HearingSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        judge_id = data.get('judge')
        date_time = data.get('date_time')
        # Validate judge availability
        if Hearing.objects.filter(judge_id=judge_id, date_time=date_time).exists():
            return Response({'error': 'Judge not available at this time.'}, status=status.HTTP_400_BAD_REQUEST)
        response = super().create(request, *args, **kwargs)
        print(f"Notification: Hearing scheduled for case {data.get('case')} at {date_time} in courtroom {data.get('courtroom')}")
        return response

    def retrieve(self, request, pk=None):
        # Get hearing schedule for a case
        hearings = Hearing.objects.filter(case_id=pk)
        serializer = self.get_serializer(hearings, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='calendar')
    def calendar(self, request):
        # List hearings by day/week/month
        period = request.query_params.get('period', 'day')
        from django.utils import timezone
        now = timezone.now()
        if period == 'day':
            hearings = Hearing.objects.filter(date_time__date=now.date())
        elif period == 'week':
            start = now - timezone.timedelta(days=now.weekday())
            end = start + timezone.timedelta(days=6)
            hearings = Hearing.objects.filter(date_time__date__range=[start.date(), end.date()])
        elif period == 'month':
            hearings = Hearing.objects.filter(date_time__month=now.month)
        else:
            hearings = Hearing.objects.all()
        serializer = self.get_serializer(hearings, many=True)
        return Response(serializer.data)

class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    @action(detail=False, methods=['post'], url_path='upload')
    def upload_document(self, request):
        data = request.data.copy()
        case_id = data.get('case')
        document_type = data.get('document_type')
        file_obj = data.get('file')
        user = request.user
        # Versioning: increment if document of same type exists for case
        last_doc = Document.objects.filter(case_id=case_id, document_type=document_type).order_by('-version').first()
        version = last_doc.version + 1 if last_doc else 1
        document = Document.objects.create(
            case_id=case_id,
            uploaded_by=user,
            document_type=document_type,
            file=file_obj,
            version=version
        )
        print(f"Audit: {user} uploaded document {document.document_id} for case {case_id} at {document.created_at}")
        return Response(self.get_serializer(document).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['get'], url_path='(?P<case_id>[^/.]+)')
    def list_documents(self, request, case_id=None):
        documents = Document.objects.filter(case_id=case_id)
        serializer = self.get_serializer(documents, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='download/(?P<document_id>[^/.]+)')
    def download_document(self, request, document_id=None):
        try:
            document = Document.objects.get(document_id=document_id)
            response = FileResponse(document.file.open(), as_attachment=True, filename=document.file.name)
            return response
        except Document.DoesNotExist:
            return Response({'error': 'Document not found'}, status=status.HTTP_404_NOT_FOUND)

class JudgeCaseViewSet(viewsets.ViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'], url_path='cases')
    def list_assigned_cases(self, request):
        judge = request.user
        cases = Case.objects.filter(judge__id=judge.id)
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'], url_path='cases/(?P<pk>[^/.]+)')
    def view_case_details(self, request, pk=None):
        case = Case.objects.get(pk=pk, judge__id=request.user.id)
        serializer = CaseSerializer(case)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], url_path='cases/(?P<pk>[^/.]+)/schedule_hearing')
    def schedule_hearing(self, request, pk=None):
        case = Case.objects.get(pk=pk, judge__id=request.user.id)
        data = request.data.copy()
        data['case'] = case.id
        data['judge'] = request.user.id
        serializer = HearingSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        print(f"Notification: Hearing scheduled for case {case.id} by Judge {request.user.id}")
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'], url_path='cases/(?P<pk>[^/.]+)/add_ruling')
    def add_ruling(self, request, pk=None):
        case = Case.objects.get(pk=pk, judge__id=request.user.id)
        data = request.data.copy()
        data['case'] = case.id
        data['judge'] = request.user.id
        serializer = RulingSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        ruling = serializer.save()
        case.status = 'CLOSED'
        case.save()
        print(f"Audit: Judge {request.user.id} added ruling {ruling.ruling_id} for case {case.id}")
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class PublicPortalViewSet(viewsets.ViewSet):
    authentication_classes = []
    permission_classes = []

    @action(detail=True, methods=['get'], url_path='cases/(?P<pk>[^/.]+)')
    def view_case_status(self, request, pk=None):
        try:
            case = Case.objects.get(pk=pk)
            serializer = PublicCaseSerializer(case)
            return Response(serializer.data)
        except Case.DoesNotExist:
            return Response({'error': 'Case not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'], url_path='judgments')
    def list_published_judgments(self, request):
        rulings = Ruling.objects.all().order_by('-decision_date')
        serializer = PublicRulingSerializer(rulings, many=True)
        return Response(serializer.data)

class ClerkCaseViewSet(viewsets.ViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def _is_clerk(self, user):
        return hasattr(user, 'role') and user.role == 'Clerk'

    @action(detail=False, methods=['get'], url_path='cases')
    def list_cases(self, request):
        if not self._is_clerk(request.user):
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        cases = Case.objects.all()
        serializer = CaseSerializer(cases, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'], url_path='cases/(?P<pk>[^/.]+)')
    def view_case_details(self, request, pk=None):
        if not self._is_clerk(request.user):
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        case = Case.objects.get(pk=pk)
        serializer = CaseSerializer(case)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'], url_path='cases/(?P<pk>[^/.]+)/assign_judge')
    def assign_judge(self, request, pk=None):
        if not self._is_clerk(request.user):
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        case = Case.objects.get(pk=pk)
        judge_id = request.data.get('judge_id')
        judge = Judge.objects.get(pk=judge_id)
        case.judge = judge
        case.status = 'ASSIGNED'
        case.save()
        print(f"Audit: Clerk {request.user.id} assigned Judge {judge_id} to Case {pk}")
        return Response(CaseSerializer(case).data)

    @action(detail=True, methods=['patch'], url_path='cases/(?P<pk>[^/.]+)/assign_defendant_lawyer')
    def assign_defendant_lawyer(self, request, pk=None):
        if not self._is_clerk(request.user):
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        case = Case.objects.get(pk=pk)
        lawyer_id = request.data.get('lawyer_id')
        lawyer = Lawyer.objects.get(pk=lawyer_id)
        party = CaseParty.objects.filter(case=case, party_type='Defendant').first()
        if party:
            party.lawyer = lawyer
            party.save()
            print(f"Audit: Clerk {request.user.id} assigned Defendant Lawyer {lawyer_id} to Case {pk}")
            return Response(CasePartySerializer(party).data)
        return Response({'error': 'Defendant party not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'], url_path='cases/(?P<pk>[^/.]+)/schedule_hearing')
    def schedule_hearing(self, request, pk=None):
        if not self._is_clerk(request.user):
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        case = Case.objects.get(pk=pk)
        data = request.data.copy()
        data['case'] = case.id
        serializer = HearingSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        hearing = serializer.save()
        print(f"Audit: Clerk {request.user.id} scheduled hearing {hearing.hearing_id} for Case {pk}")
        return Response(HearingSerializer(hearing).data, status=status.HTTP_201_CREATED)

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'], url_path='(?P<recipient_type>[^/.]+)/(?P<recipient_id>[^/.]+)')
    def list_by_recipient(self, request, recipient_type=None, recipient_id=None):
        read_status = request.query_params.get('read_status')
        filters = {'recipient_type': recipient_type, 'recipient_id': recipient_id}
        if read_status is not None:
            filters['read_status'] = read_status.lower() == 'true'
        notifications = Notification.objects.filter(**filters)
        serializer = self.get_serializer(notifications, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['patch'], url_path='read')
    def mark_as_read(self, request, pk=None):
        notification = self.get_object()
        notification.read_status = True
        notification.save()
        return Response(self.get_serializer(notification).data)

    def perform_create(self, serializer):
        notification = serializer.save()
        print(f"Mock Notification: {notification.title} - {notification.message} (to {notification.recipient_type} {notification.recipient_id})")

# Example event triggers (to be called from other modules):
def notify_clerk_case_filed(case):
    Notification.objects.create(
        recipient_type='CLERK',
        recipient_id=case.court.clerks.first().clerk_id if case.court.clerks.exists() else 0,
        case=case,
        title='New Case Filed',
        message=f'Case {case.case_id} filed by lawyer.'
    )
    print(f"Mock Notification: Case {case.case_id} filed - Clerk notified.")

def notify_judge_assigned(case):
    Notification.objects.create(
        recipient_type='JUDGE',
        recipient_id=case.judge.judge_id if case.judge else 0,
        case=case,
        title='Judge Assigned',
        message=f'You have been assigned to case {case.case_id}.'
    )
    print(f"Mock Notification: Judge assigned to case {case.case_id}.")

def notify_hearing_scheduled(hearing):
    Notification.objects.create(
        recipient_type='JUDGE',
        recipient_id=hearing.judge.judge_id,
        case=hearing.case,
        title='Hearing Scheduled',
        message=f'Hearing for case {hearing.case.case_id} scheduled.'
    )
    for party in hearing.case.parties.all():
        if party.lawyer:
            Notification.objects.create(
                recipient_type='LAWYER',
                recipient_id=party.lawyer.lawyer_id,
                case=hearing.case,
                title='Hearing Scheduled',
                message=f'Hearing for case {hearing.case.case_id} scheduled.'
            )
    print(f"Mock Notification: Hearing scheduled for case {hearing.case.case_id}.")

def notify_document_uploaded(document):
    case = document.case
    judge_id = case.judge.judge_id if case.judge else None
    if judge_id:
        Notification.objects.create(
            recipient_type='JUDGE',
            recipient_id=judge_id,
            case=case,
            title='Document Uploaded',
            message=f'Document uploaded for case {case.case_id}.'
        )
    # Notify opposing lawyer (if exists)
    for party in case.parties.all():
        if party.lawyer and party.lawyer.lawyer_id != document.uploaded_by.id:
            Notification.objects.create(
                recipient_type='LAWYER',
                recipient_id=party.lawyer.lawyer_id,
                case=case,
                title='Document Uploaded',
                message=f'Document uploaded for case {case.case_id}.'
            )
    print(f"Mock Notification: Document uploaded for case {case.case_id}.")

class WorkflowEventViewSet(viewsets.ViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['get'], url_path='events/(?P<case_id>[^/.]+)')
    def list_events(self, request, case_id=None):
        events = WorkflowEvent.objects.filter(case_id=case_id).order_by('-executed_at')
        serializer = WorkflowEventSerializer(events, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'], url_path='trigger')
    def trigger_event(self, request):
        case_id = request.data.get('case_id')
        trigger = request.data.get('trigger')
        action_taken = request.data.get('action_taken', '')
        case = Case.objects.get(pk=case_id)
        event = WorkflowEvent.objects.create(case=case, trigger=trigger, action_taken=action_taken)
        # Send notification to relevant parties
        if trigger == 'LAWYER_FILED_CASE':
            notify_clerk_case_filed(case)
        elif trigger == 'CLERK_ASSIGNED_JUDGE':
            notify_judge_assigned(case)
        elif trigger == 'HEARING_SCHEDULED':
            hearing = case.hearings.order_by('-date_time').first()
            if hearing:
                notify_hearing_scheduled(hearing)
        elif trigger == 'DOCUMENT_UPLOADED':
            document = case.documents.order_by('-created_at').first()
            if document:
                notify_document_uploaded(document)
        elif trigger == 'RULING_ADDED':
            pass  # Add notification logic if needed
        print(f"Audit: Workflow event {trigger} triggered for case {case_id}")
        return Response(WorkflowEventSerializer(event).data, status=status.HTTP_201_CREATED)
