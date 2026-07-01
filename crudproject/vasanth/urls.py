from django.urls import path
from vasanth.views import addstudent
from vasanth.views import  studentreport
from vasanth.views import delstudent
from vasanth.views import updatestudent
from django.contrib.auth.decorators import login_required


urlpatterns=[
    path('newstud/',addstudent),
    path('studreport/',studentreport),
    path('delete/<int:id>',delstudent),
    path('update/<int:id>',updatestudent),
    path('getstudentdetail/<int:pk>/',login_required(studentreport)),
]