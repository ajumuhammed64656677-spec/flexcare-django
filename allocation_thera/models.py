from django.db import models
from therapist_registration.models import TherapistRegistration
from patient_registration.models import PatientRegistration
# Create your models here.

class AllocationThera(models.Model):
    allct_id = models.AutoField(primary_key=True)
    # p_id = models.IntegerField()
    p = models.ForeignKey(PatientRegistration,on_delete=models.CASCADE)
    # t_id = models.IntegerField()
    t = models.ForeignKey(TherapistRegistration,on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    notes = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'allocation_thera'


