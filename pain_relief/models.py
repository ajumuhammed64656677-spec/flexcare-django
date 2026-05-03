from django.db import models

# Create your models here.
class PainRelief(models.Model):
    relief_id = models.AutoField(primary_key=True)
    tip_title = models.CharField(max_length=45)
    tip_description = models.CharField(max_length=200)

    class Meta:
        managed = False
        db_table = 'pain_relief'
