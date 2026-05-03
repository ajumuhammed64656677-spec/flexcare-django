from django.db import models

# Create your models here.
class HealthRoutineSugg(models.Model):
    sugg_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=45)
    category = models.CharField(max_length=45)
    details = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'health_routine_sugg'




