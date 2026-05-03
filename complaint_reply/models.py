from django.db import models
from patient_registration.models import PatientRegistration
# Create your models here.
class ComplaintReply(models.Model):
    comp_id = models.AutoField(primary_key=True)
    # p_id = models.IntegerField()
    p = models.ForeignKey(PatientRegistration,on_delete=models.CASCADE,db_column='p_id')
    complaint_title = models.CharField(max_length=45)
    complaint_text = models.CharField(max_length=45)
    reply_message = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'complaint_reply'

