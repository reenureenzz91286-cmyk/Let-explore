from django.shortcuts import render
from django.http import HttpResponse
from .models import place
from .models import Team
# Create your views renderhere.
def index(request):
    obj=place.objects.all()
    obj1=Team.objects.all()
    return render(request,'index.html',{'result':obj,'t_result1':obj1})