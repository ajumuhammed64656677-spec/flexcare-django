from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class OldLogin(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    type = models.CharField(max_length=45)
    u_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'login'

class User(AbstractUser):
    ROLE_CHOICES=(
        ('ADMIN','Admin'),
        ('DOCTOR','Doctor'),
        ('THERAPIST','Therapist'),
        ('PATIENT','Patient'),
        ('ASSISTANT','Assistant'),
    )
    role=models.CharField(max_length=20,
          choices=ROLE_CHOICES)
    is_approved=models.BooleanField(default=False)