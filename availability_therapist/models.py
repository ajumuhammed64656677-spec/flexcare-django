from django.db import models
from therapist_registration.models import TherapistRegistration
# Create your models here.
class AvailabilityTherapist(models.Model):
    thera_avb_id = models.AutoField(primary_key=True)
    # t_id = models.IntegerField()
    t = models.ForeignKey(TherapistRegistration,on_delete=models.CASCADE,db_column='t_id')
    date = models.DateField(null=True, blank=True)
    time = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'availability_therapist'
