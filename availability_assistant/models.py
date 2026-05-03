from django.db import models
from assistant_registration.models import AssistantRegistration
# Create your models here.
class AvailabilityAssistant(models.Model):
    asst_avb_id = models.AutoField(primary_key=True)
    # a_id = models.IntegerField()
    a = models.ForeignKey(AssistantRegistration,on_delete=models.CASCADE,db_column='a_id')
    date = models.DateField(null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'availability_assistant'
