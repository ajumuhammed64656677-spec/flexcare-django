from django.db import models
from login.models import User

class PatientRegistration(models.Model):
    p_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        User,
        db_column='user_id',
        on_delete=models.CASCADE,
        related_name='patient_profile'
    )
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    age = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)
    address = models.CharField(max_length=45)

    def __str__(self):
        return self.fullname
    class Meta:
        managed = False
        db_table = 'patient_registration'

