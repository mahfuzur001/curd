from django.urls import path
from .views import *
urlpatterns = [
    path('',home,name='home'),
    path('addstudent/',addstudent,name='addstudent'),
    path('updatestudent/<int:id>/',updatestudent,name='updatestudent'),
    path('studentdelete/<int:id>/',studentdelete,name='studentdelete'),
]
