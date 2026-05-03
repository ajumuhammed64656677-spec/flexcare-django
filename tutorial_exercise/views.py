from django.shortcuts import render
from tutorial_exercise.models import TutorialExercise
from django.core.files.storage import FileSystemStorage
# Create your views here.
def add_tutorial(request):
    if request.method == 'POST':
        obj = TutorialExercise()
        obj.category = request.POST.get('category')
        obj.description = request.POST.get('description')
        my_file = request.FILES['video']
        fs = FileSystemStorage()
        filename=fs.save(my_file.name, my_file)
        obj.video_file =  filename
        obj.save()
    return render(request,'tutorial_exercise/add_tutorial.html')
def view_tutorial(request):
    obj = TutorialExercise.objects.all()
    context  = {
        'exercise':obj
    }
    return render(request,'tutorial_exercise/view_tutorial.html',context)

