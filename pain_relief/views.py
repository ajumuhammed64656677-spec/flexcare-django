from django.shortcuts import render
from pain_relief.models import PainRelief
# Create your views here.
def pain_relief_tips(request):
    if request.method == 'POST':
        obj = PainRelief()
        obj.tip_title = request.POST.get('title')
        obj.tip_description = request.POST.get('description')
        obj.save()
    return render(request,'pain_relief/pain_relief_tips.html')
def view_pain_relief_tips(request):
    obj = PainRelief.objects.all()
    context = {
        'relief':obj
    }
    return  render(request,'pain_relief/view_pain_relief_tips.html',context)