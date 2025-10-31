from django.urls import path
from .import views

urlpatterns=[
    path("hello/",view=views.hello),
    path("hi/",view=views.hi),
    path("reg_user/",view=views.reg_user)
]