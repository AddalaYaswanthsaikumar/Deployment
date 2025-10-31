from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import coders

# Create your views here.

def hello(req):
    return HttpResponse("Hi Welcome To django")

def hi(req):
    return HttpResponse("Yaswanth")

@csrf_exempt
def reg_user(req):
    user_name=req.POST.get("user_name"),
    user_age=req.POST.get("user_age")
    print(user_name,user_age)
    coder=coders.objects.create(name=user_name,age=user_age)
    coder.save()

    return HttpResponse("user_details")
