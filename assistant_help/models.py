from django.db import models
from patient_registration.models import PatientRegistration
from assistant_registration.models import AssistantRegistration

# Create your models here.
class HelpAssistant(models.Model):
    req_id = models.AutoField(primary_key=True)
    # p_id = models.IntegerField()
    p = models.ForeignKey(PatientRegistration,on_delete=models.CASCADE)
    # a_id = models.IntegerField()
    a = models.ForeignKey(AssistantRegistration,on_delete=models.CASCADE)
    req_type = models.CharField(max_length=45)
    date = models.DateField()
    time = models.TimeField()
    notes = models.CharField(max_length=45)
    status = models.CharField(max_length=45)
    location = models.TextField()
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    class Meta:
        db_table = 'help_assistant'
