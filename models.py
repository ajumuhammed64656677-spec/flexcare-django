# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class TherapistRegistration(models.Model):
    t_id = models.AutoField(primary_key=True)
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    qualification = models.CharField(max_length=45)
    specializaion = models.CharField(max_length=45)
    id_proof = models.CharField(max_length=1000)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = ' therapist_registration'


class AllocationThera(models.Model):
    allct_id = models.AutoField(primary_key=True)
    p_id = models.IntegerField()
    t_id = models.IntegerField()
    date = models.CharField(max_length=45)
    time = models.CharField(max_length=45)
    notes = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'allocation_thera'


class Appointment(models.Model):
    apptmt_id = models.AutoField(primary_key=True)
    p_id = models.IntegerField()
    type = models.CharField(max_length=45)
    date = models.CharField(max_length=45)
    time = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'appointment'


class AssistantRegistration(models.Model):
    a_id = models.AutoField(primary_key=True)
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'assistant_registration'


class AvailabilityAssistant(models.Model):
    asst_avb_id = models.AutoField(primary_key=True)
    a_id = models.CharField(max_length=45)
    date = models.CharField(max_length=45)
    time = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'availability_assistant'


class AvailabilityDoctor(models.Model):
    doc_avb_id = models.AutoField(primary_key=True)
    d_id = models.IntegerField()
    date = models.CharField(max_length=45)
    time = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'availability_doctor'


class AvailabilityTherapist(models.Model):
    thera_avb_id = models.AutoField(primary_key=True)
    t_id = models.IntegerField()
    date = models.CharField(max_length=45)
    time = models.CharField(max_length=45)
    status = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'availability_therapist'


class Chat(models.Model):
    chat_id = models.AutoField(primary_key=True)
    p_id = models.IntegerField()
    d_id = models.IntegerField()
    t_id = models.IntegerField()
    message = models.CharField(max_length=45)
    sender_type = models.CharField(max_length=45)
    receiver_type = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'chat'


class ComplaintReply(models.Model):
    comp_id = models.AutoField(primary_key=True)
    p_id = models.CharField(max_length=45)
    complaint_title = models.CharField(max_length=45)
    complaint_text = models.CharField(max_length=45)
    reply_message = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'complaint_reply'


class DoctorMedicalReport(models.Model):
    med_rep_d_id = models.IntegerField(primary_key=True)
    p_id = models.IntegerField()
    date = models.CharField(max_length=45)
    diagnosis = models.CharField(max_length=45)
    prescription = models.CharField(max_length=45)
    test_suggested = models.CharField(max_length=45)
    reprt_file = models.CharField(max_length=1000, db_collation='big5_chinese_ci')

    class Meta:
        managed = False
        db_table = 'doctor_medical_report'


class DoctorRegistration(models.Model):
    d_id = models.AutoField(primary_key=True)
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    qualification = models.CharField(max_length=45)
    specialization = models.CharField(max_length=45)
    id_proof = models.CharField(max_length=1000)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'doctor_registration'


class HealthRoutineSugg(models.Model):
    sugg_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=45)
    category = models.CharField(max_length=45)
    details = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'health_routine_sugg'


class HelpAssistant(models.Model):
    req_id = models.AutoField(primary_key=True)
    p_id = models.CharField(max_length=45)
    a_id = models.CharField(max_length=45)
    req_type = models.CharField(max_length=45)
    date = models.CharField(max_length=45)
    time = models.CharField(max_length=45)
    notes = models.CharField(max_length=45)
    status = models.CharField(max_length=45)
    location = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'help_assistant'


class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)
    type = models.CharField(max_length=45)
    u_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'login'


class MedicalReportThera(models.Model):
    med_rep_t_id = models.AutoField(primary_key=True)
    p_id = models.IntegerField()
    date = models.CharField(max_length=45)
    medical_condition = models.CharField(max_length=45)
    therapy_notes = models.CharField(max_length=45)
    rep_file = models.CharField(max_length=1000)

    class Meta:
        managed = False
        db_table = 'medical_report_thera'


class PainRelief(models.Model):
    relief_id = models.AutoField(primary_key=True)
    tip_title = models.CharField(max_length=45)
    tip_description = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'pain_relief'


class PatientRegistration(models.Model):
    p_id = models.AutoField(primary_key=True)
    fullname = models.CharField(max_length=45)
    email = models.CharField(max_length=45)
    phone = models.CharField(max_length=45)
    age = models.CharField(max_length=45)
    gender = models.CharField(max_length=45)
    address = models.CharField(max_length=45)
    username = models.CharField(max_length=45)
    password = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'patient_registration'


class Reviews(models.Model):
    rev_id = models.AutoField(primary_key=True)
    p_id = models.IntegerField()
    type = models.CharField(max_length=45)
    rating = models.CharField(max_length=45)
    review_txt = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'reviews'


class TutorialExercise(models.Model):
    tutl_id = models.AutoField(primary_key=True)
    category = models.CharField(max_length=45)
    description = models.CharField(max_length=45)
    video_file = models.CharField(max_length=45)

    class Meta:
        managed = False
        db_table = 'tutorial_exercise'
