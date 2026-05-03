from django.shortcuts import render
from health_routine_sugg.models import HealthRoutineSugg
# Create your views here.
def health_routine_suggs(request):
    if request.method == 'POST':
        obj = HealthRoutineSugg()
        obj.title = request.POST.get('title')
        obj.category = request.POST.get('category')
        obj.details = request.POST.get('details')
        obj.save()
    return render(request,'health_routine_sugg/health_routine_suggestions.html')
def view_health_rou_suggs(request):
    obj = HealthRoutineSugg.objects.all()
    context = {
        'health':obj
    }
    return render(request,'health_routine_sugg/view_health_routine_suggestions.html',context)