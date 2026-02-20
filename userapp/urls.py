from django.contrib import admin
from django.urls import path, include
from .import views
urlpatterns = [
    path('usersignup/', views.usersignup, name="usersignup"),
    path('userhome/', views.userhome, name="userhome"),
    path('carbonfootprint/', views.carbonfootprint, name="carbonfootprint"),
    path("viewalldetails/", views.viewalldetails, name="viewalldetails"), 
    path('calculate_carbon/', views.calculate_carbon, name="calculate_carbon"),
    path('viewcarbonresult/', views.viewcarbonresult, name="viewcarbonresult"),
    path('viewcarbonreview/', views.viewcarbonreview, name="viewcarbonreview"),
    path('view_student_details/', views.view_student_details, name="view_student_details"),
    path('save_student_details/', views.save_student_details, name="save_student_details"),
    path('student_carbon_footprint/<int:student_id>/', views.student_carbon_footprint, name="student_carbon_footprint")

]