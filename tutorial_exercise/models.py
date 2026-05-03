from django.db import models

# Create your models here.
class TutorialExercise(models.Model):
    tutl_id = models.AutoField(primary_key=True)
    category = models.CharField(max_length=45)
    description = models.CharField(max_length=45)
    video_file = models.FileField(upload_to='videos/')

    class Meta:
        managed = False
        db_table = 'tutorial_exercise'
