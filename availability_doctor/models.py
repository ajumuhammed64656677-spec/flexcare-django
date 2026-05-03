from django.db import models
from doctor_registration.models import DoctorRegistration
# Create your models here.
class AvailabilityDoctor(models.Model):
    doc_avb_id = models.AutoField(primary_key=True)
    # d_id = models.IntegerField()
    d = models.ForeignKey(DoctorRegistration,on_delete=models.CASCADE,db_column='d_id')
    date = models.DateField(null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'availability_doctor'
