from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Court, Judge, Clerk, LawFirm, Lawyer, Litigant, Case, CaseParty, Hearing, Document, Ruling, Notification, WorkflowEvent

class CourtModuleTest(TestCase):
    def test_create_court(self):
        court = Court.objects.create(name="Lusaka High Court", level="High", jurisdiction="Lusaka Province", address="Independence Avenue, Lusaka", contact_info="0211-123456")
        self.assertEqual(Court.objects.count(), 1)
        self.assertEqual(court.name, "Lusaka High Court")

class CaseModuleTest(TestCase):
    def test_create_case(self):
        court = Court.objects.create(name="Ndola Magistrate Court", level="Magistrate", jurisdiction="Copperbelt Province", address="Kwacha Road, Ndola", contact_info="0212-654321")
        case = Case.objects.create(title="State vs. Mwansa", description="Theft case in Ndola", court=court)
        self.assertEqual(Case.objects.count(), 1)
        self.assertEqual(case.title, "State vs. Mwansa")

class JudgeModuleTest(TestCase):
    def test_assign_judge(self):
        court = Court.objects.create(name="Kitwe Local Court", level="Local", jurisdiction="Kitwe", address="Freedom Way, Kitwe", contact_info="0212-111222")
        judge = Judge.objects.create(full_name="Justice Chanda", specialization="Criminal", assigned_court=court)
        case = Case.objects.create(title="Phiri vs. Banda", description="Land dispute", court=court, judge=judge)
        self.assertEqual(case.judge.full_name, "Justice Chanda")

class ClerkModuleTest(TestCase):
    def test_assign_defendant_lawyer(self):
        court = Court.objects.create(name="Livingstone High Court", level="High", jurisdiction="Southern Province", address="Mosi-oa-Tunya Road, Livingstone", contact_info="0213-333444")
        lawyer = Lawyer.objects.create(full_name="Mwila Mumba", bar_number="ZAM001", specialization="Civil")
        case = Case.objects.create(title="State vs. Zulu", description="Traffic offense", court=court)
        party = CaseParty.objects.create(case=case, party_type="Defendant", party_name="Zulu", lawyer=lawyer)
        self.assertEqual(party.lawyer.full_name, "Mwila Mumba")

class HearingModuleTest(TestCase):
    def test_schedule_hearing(self):
        court = Court.objects.create(name="Chipata Magistrate Court", level="Magistrate", jurisdiction="Eastern Province", address="Great East Road, Chipata", contact_info="0216-555666")
        judge = Judge.objects.create(full_name="Justice Phiri", specialization="Family", assigned_court=court)
        case = Case.objects.create(title="Mwanza vs. Tembo", description="Divorce case", court=court, judge=judge)
        hearing = Hearing.objects.create(case=case, judge=judge, date_time="2025-09-01T10:00:00Z", courtroom="Courtroom 1")
        self.assertEqual(Hearing.objects.count(), 1)

class DocumentModuleTest(TestCase):
    def test_upload_document(self):
        court = Court.objects.create(name="Mansa Local Court", level="Local", jurisdiction="Luapula Province", address="Kasama Road, Mansa", contact_info="0215-777888")
        case = Case.objects.create(title="State vs. Mulenga", description="Assault case", court=court)
        user = get_user_model().objects.create(username="lawyer_zambia")
        document = Document.objects.create(case=case, uploaded_by=user, document_type="Evidence", file="evidence.pdf")
        self.assertEqual(Document.objects.count(), 1)

class NotificationModuleTest(TestCase):
    def test_create_notification(self):
        notification = Notification.objects.create(recipient_type="CLERK", recipient_id=1, title="New Case Filed", message="A new case has been filed in Lusaka High Court.")
        self.assertEqual(Notification.objects.count(), 1)

class WorkflowAutomationTest(TestCase):
    def test_trigger_event(self):
        court = Court.objects.create(name="Solwezi Magistrate Court", level="Magistrate", jurisdiction="North-Western Province", address="Independence Road, Solwezi", contact_info="0214-999000")
        case = Case.objects.create(title="State vs. Chileshe", description="Fraud case", court=court)
        event = WorkflowEvent.objects.create(case=case, trigger="LAWYER_FILED_CASE", action_taken="Filed by lawyer in Solwezi")
        self.assertEqual(WorkflowEvent.objects.count(), 1)