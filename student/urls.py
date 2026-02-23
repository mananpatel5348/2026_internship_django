from django.urls import path
from . import views

urlpatterns = [
   path("home/",views.studentHome),
   path("dashboard/",views.studentDashboard),
   path("servicelist/",views.serviceList, name="serviceList"),
   path("createservice/",views.createService, name="createService"),  
]