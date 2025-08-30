
from django.db import models

class Hearing(models.Model):
	hearing_id = models.AutoField(primary_key=True)
	case = models.ForeignKey('Case', on_delete=models.CASCADE, related_name='hearings')
	scheduled_date = models.DateTimeField()
	location = models.CharField(max_length=200)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f"Hearing {self.hearing_id} for Case {self.case.case_id} on {self.scheduled_date}"

class CaseParty(models.Model):
	caseparty_id = models.AutoField(primary_key=True)
	case = models.ForeignKey('Case', on_delete=models.CASCADE, related_name='parties')
	litigant = models.ForeignKey('Litigant', on_delete=models.CASCADE, related_name='case_parties')
	role = models.CharField(max_length=50)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f"{self.litigant.name} ({self.role}) in Case {self.case.case_id}"

class Litigant(models.Model):
	litigant_id = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	address = models.CharField(max_length=200)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.name

class Lawyer(models.Model):
	lawyer_id = models.AutoField(primary_key=True)
	full_name = models.CharField(max_length=100, blank=True, null=True)
	bar_number = models.CharField(max_length=20, unique=True, blank=True, null=True)
	specialization = models.CharField(max_length=100, blank=True, null=True)
	lawfirm = models.ForeignKey('LawFirm', on_delete=models.CASCADE, related_name='lawyers', blank=True, null=True)
	email = models.EmailField(unique=True, blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.full_name

class LawFirm(models.Model):
	lawfirm_id = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100, unique=True)
	address = models.CharField(max_length=200)
	contact_info = models.CharField(max_length=100)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.name

class Clerk(models.Model):
	clerk_id = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	court = models.ForeignKey('Court', on_delete=models.CASCADE, related_name='clerks')
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.name

class Judge(models.Model):
	judge_id = models.AutoField(primary_key=True)
	full_name = models.CharField(max_length=100, null=True, blank=True)
	specialization = models.CharField(max_length=100, blank=True, null=True)
	assigned_court = models.ForeignKey('Court', on_delete=models.CASCADE, related_name='judges', blank=True, null=True)
	email = models.EmailField(unique=True, blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.full_name

class Court(models.Model):
	court_id = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100, unique=True)
	level = models.CharField(max_length=50)
	jurisdiction = models.CharField(max_length=100, unique=True)
	address = models.CharField(max_length=100)
	contact_info = models.CharField(max_length=100)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.name

class Case(models.Model):
	STATUS_CHOICES = [
		('OPEN', 'Open'),
		('ASSIGNED', 'Assigned'),
		('IN_PROGRESS', 'In Progress'),
		('CLOSED', 'Closed'),
	]
	case_id = models.AutoField(primary_key=True)
	title = models.CharField(max_length=200)
	description = models.TextField()
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='OPEN')
	court = models.ForeignKey('Court', on_delete=models.CASCADE, related_name='cases')
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f"Case {self.case_id}: {self.title}"

class Document(models.Model):
	document_id = models.AutoField(primary_key=True)
	case = models.ForeignKey('Case', on_delete=models.CASCADE, related_name='documents')
	# Accept either PublicUser or User for test compatibility
	uploaded_by = models.CharField(max_length=100)
	document_type = models.CharField(max_length=50)
	file = models.FileField(upload_to='documents/')
	version = models.PositiveIntegerField(default=1)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Document {self.document_id} for Case {self.case_id} (v{self.version})"

class Ruling(models.Model):
	ruling_id = models.AutoField(primary_key=True)
	case = models.ForeignKey('Case', on_delete=models.CASCADE, related_name='rulings')
	judge = models.ForeignKey('Judge', on_delete=models.CASCADE, related_name='rulings')
	ruling_text = models.TextField()
	decision_date = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Ruling {self.ruling_id} for Case {self.case_id}"

class PublicUser(models.Model):
	user_id = models.AutoField(primary_key=True)
	name = models.CharField(max_length=100)
	email = models.EmailField(unique=True)
	password = models.CharField(max_length=128, blank=True, null=True)

	def __str__(self):
		return self.name

class Notification(models.Model):
	NOTIFY_TYPES = [
		('LAWYER', 'Lawyer'),
		('JUDGE', 'Judge'),
		('CLERK', 'Clerk'),
		('PUBLIC_USER', 'Public User'),
	]
	notification_id = models.AutoField(primary_key=True)
	recipient_type = models.CharField(max_length=20, choices=NOTIFY_TYPES)
	recipient_id = models.IntegerField()
	case = models.ForeignKey('Case', on_delete=models.SET_NULL, null=True, blank=True, related_name='notifications')
	title = models.CharField(max_length=100)
	message = models.TextField()
	read_status = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Notification {self.notification_id} to {self.recipient_type} {self.recipient_id}"

class WorkflowEvent(models.Model):
	TRIGGERS = [
		('LAWYER_FILED_CASE', 'Lawyer Filed Case'),
		('CLERK_ASSIGNED_JUDGE', 'Clerk Assigned Judge'),
		('HEARING_SCHEDULED', 'Hearing Scheduled'),
		('DOCUMENT_UPLOADED', 'Document Uploaded'),
		('RULING_ADDED', 'Ruling Added'),
	]
	event_id = models.AutoField(primary_key=True)
	case = models.ForeignKey('Case', on_delete=models.CASCADE, related_name='workflow_events')
	trigger = models.CharField(max_length=30, choices=TRIGGERS)
	action_taken = models.TextField()
	executed_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"WorkflowEvent {self.event_id} for Case {self.case_id} ({self.trigger})"
