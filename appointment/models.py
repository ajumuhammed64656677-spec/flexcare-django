from django.db import models
from patient_registration.models import PatientRegistration
from therapist_registration.models import TherapistRegistration
from doctor_registration.models import DoctorRegistration
 # Create your models here.

class Appointment(models.Model):
    apptmt_id = models.AutoField(primary_key=True)

    p = models.ForeignKey(
        PatientRegistration,
        on_delete=models.CASCADE,
        db_column='p_id'
    )

    doctor = models.ForeignKey(
        DoctorRegistration,
        on_delete=models.CASCADE,
        db_column='d_id',
        null=True,
        blank=True
    )

    therapist = models.ForeignKey(
        TherapistRegistration,
        on_delete=models.CASCADE,
        db_column='t_id',
        null=True,
        blank=True
    )

    type = models.CharField(max_length=45)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'appointment'
