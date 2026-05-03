from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .models import Conversation, Message
from doctor_registration.models import DoctorRegistration
from therapist_registration.models import TherapistRegistration

User = get_user_model()


# -----------------------------
# Inbox
# -----------------------------
# @login_required
# def inbox_view(request):
#
#     conversations = Conversation.objects.filter(
#         user1=request.user
#     ) | Conversation.objects.filter(
#         user2=request.user
#     )
#
#     return render(request, 'chat/inbox.html', {
#         'conversations': conversations
#     })
@login_required
def inbox_view(request):

    conversations = Conversation.objects.filter(
        user1=request.user
    ) | Conversation.objects.filter(
        user2=request.user
    )

    convo_data = []

    for convo in conversations:

        # find the other user
        other_user = convo.user2 if convo.user1 == request.user else convo.user1

        # get full name safely
        full_name = other_user.username   # fallback

        if hasattr(other_user, 'patient_profile'):
            full_name = other_user.patient_profile.fullname

        elif hasattr(other_user, 'doctorregistration'):
            full_name = other_user.doctorregistration.fullname

        elif hasattr(other_user, 'therapistregistration'):
            full_name = other_user.therapistregistration.fullname

        convo_data.append({
            'id': convo.id,
            'name': full_name
        })

    return render(request, 'chat/inbox.html', {
        'conversations': convo_data
    })

# -----------------------------
# Start Conversation
# -----------------------------
@login_required
def start_conversation_view(request, user_id):

    other_user = get_object_or_404(User, id=user_id)

    conversation, created = Conversation.objects.get_or_create(
        user1=min(request.user, other_user, key=lambda u: u.id),
        user2=max(request.user, other_user, key=lambda u: u.id)
    )

    return redirect('chat_room', conversation.id)


# -----------------------------
# Chat Room
# -----------------------------
@login_required
def chat_room_view(request, conversation_id):

    conversation = get_object_or_404(Conversation, id=conversation_id)
    messages = conversation.messages.all().order_by('created_at')

    # function to get fullname safely
    def get_fullname(user):
        if hasattr(user, 'patient_profile'):
            return user.patient_profile.fullname
        elif hasattr(user, 'doctorregistration'):
            return user.doctorregistration.fullname
        elif hasattr(user, 'therapistregistration'):
            return user.therapistregistration.fullname
        return user.username

    # create dictionary of sender names
    sender_names = {}
    for msg in messages:
        sender_names[msg.sender.id] = get_fullname(msg.sender)

    return render(request, 'chat/chat_room.html', {
        'conversation': conversation,
        'messages': messages,
        'sender_names': sender_names
    })
# @login_required
# def chat_room_view(request, conversation_id):
#     conversation = get_object_or_404(
#         Conversation,
#         id=conversation_id
#     )
#
#     messages = conversation.messages.all().order_by('created_at')
#
#     # Detect role
#     role = None
#
#     if hasattr(request.user, 'doctorregistration'):
#         role = 'doctor'
#
#     elif hasattr(request.user, 'therapistregistration'):
#         role = 'therapist'
#
#     else:
#         role = 'patient'
#
#
#     return render(request, 'chat/chat_room.html', {
#         'conversation': conversation,
#         'messages': messages,
#         'role': role
#     })
# -----------------------------
# Send Message
# -----------------------------
@login_required
def send_message_view(request, conversation_id):

    if request.method == 'POST':

        conversation = get_object_or_404(
            Conversation,
            id=conversation_id
        )

        text = request.POST.get('message')

        if text:
            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                message_text=text
            )

    return redirect('chat_room', conversation_id)

def patient_doctor_list(request):

    doctors = DoctorRegistration.objects.all()

    return render(request, 'chat/patient_doctor_list.html', {
        'doctors': doctors
    })

def patient_therapist_list(request):

    therapists = TherapistRegistration.objects.all()

    return render(request, 'chat/patient_therapist_list.html', {
        'therapists': therapists
    })

