from django.db import models
from patient_registration.models import PatientRegistration
# Create your models here.
class MedicalReportThera(models.Model):
    med_rep_t_id = models.AutoField(primary_key=True)
    # p_id = models.IntegerField()
    p = models.ForeignKey(PatientRegistration,on_delete=models.CASCADE,db_column='p_id')
    date = models.DateField()
    medical_condition = models.CharField(max_length=45)
    therapy_notes = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'medical_report_thera'
