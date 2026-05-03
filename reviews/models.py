from django.db import models
from patient_registration.models import PatientRegistration
# Create your models here.
class Reviews(models.Model):
    rev_id = models.AutoField(primary_key=True)
    # p_id = models.CharField(max_length=45)
    p = models.ForeignKey(PatientRegistration,on_delete=models.CASCADE,db_column='p_id')
    type = models.CharField(max_length=45)
    rating = models.CharField(max_length=45)
    review_txt = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'reviews'
