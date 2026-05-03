from django.db import models
from login.models import User

class AssistantRegistration(models.Model):
    a_id = models.AutoField(primary_key=True)
    user =  user = models.OneToOneField(
        User,
        db_column='user_id',
        on_delete=models.CASCADE,
        related_name='assistant_profile'
    )
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    status = models.CharField(max_length=45)


    def __str__(self):
        return self.fullname

    class Meta:
        managed = False
        db_table = 'assistant_registration'





