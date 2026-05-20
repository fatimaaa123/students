from django.shortcuts import render
from .models import Student
# Create your views here.

def profile(request):
    student = Student.objects.first()
    return render(request, 'students/profile.html',{'student':student})
