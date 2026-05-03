from django.db import models
from patient_registration.models import PatientRegistration
# Create your models here.
class DoctorMedicalReport(models.Model):
    med_rep_d_id = models.AutoField(primary_key=True)
    # p_id = models.IntegerField()
    p = models.ForeignKey(PatientRegistration,on_delete=models.CASCADE)
    date = models.DateField()
    diagnosis = models.CharField(max_length=45)
    prescription = models.CharField(max_length=45)
    test_suggested = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'doctor_medical_report'
