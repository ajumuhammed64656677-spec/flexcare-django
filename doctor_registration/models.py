from django.db import models
from login.models import User

class DoctorRegistration(models.Model):
    d_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='doctor_profile'
    )

    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    qualification = models.CharField(max_length=45)
    id_proof = models.FileField(upload_to='id_proofs/')
    specialization = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    def __str__(self):
        return self.fullname

    class Meta:
        managed = False
        db_table = 'doctor_registration'


