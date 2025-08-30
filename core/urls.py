from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CourtViewSet, JudgeViewSet, ClerkViewSet, LawFirmViewSet, LawyerViewSet, LitigantViewSet, CaseViewSet, HearingViewSet, DocumentViewSet, JudgeCaseViewSet, PublicPortalViewSet, ClerkCaseViewSet, NotificationViewSet, WorkflowEventViewSet

router = DefaultRouter()
router.register(r'courts', CourtViewSet, basename='court')
router.register(r'judges', JudgeViewSet)
router.register(r'clerks', ClerkViewSet)
router.register(r'lawfirms', LawFirmViewSet)
router.register(r'lawyers', LawyerViewSet)
router.register(r'litigants', LitigantViewSet)
router.register(r'cases', CaseViewSet)
router.register(r'hearings', HearingViewSet)
router.register(r'documents', DocumentViewSet)
router.register(r'judge', JudgeCaseViewSet, basename='judge')
router.register(r'public', PublicPortalViewSet, basename='public')
router.register(r'clerk', ClerkCaseViewSet, basename='clerk')
router.register(r'notifications', NotificationViewSet)
router.register(r'workflow', WorkflowEventViewSet, basename='workflow')

urlpatterns = [
    path('api/registration/', include(router.urls)),
]
