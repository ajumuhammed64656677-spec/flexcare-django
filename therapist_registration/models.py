from django.db import models
from login.models import User

class TherapistRegistration(models.Model):
    t_id = models.AutoField(primary_key=True)
    user = models.OneToOneField(
        User,
        db_column='user_id',
        on_delete=models.CASCADE,
        related_name='therapist_profile'
    )
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    qualification = models.CharField(max_length=45)
    specialization = models.CharField(max_length=255)
    id_proof = models.FileField(upload_to='id_proofs/')
    status = models.CharField(max_length=45)

    def __str__(self):
        return self.fullname

    class Meta:
        managed = False
        db_table = 'therapist_registration'

