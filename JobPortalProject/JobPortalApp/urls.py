from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.Home, name='home'),

    path('adduser/', views.User, name='adduser'),

    path('addjob/', views.AddJob, name='addjob'),

    path('viewjobs/', views.ViewJobs, name='viewjobs'),

    path('editjob/<int:id>/', views.EditJob, name='editjob'),

    path('updatejob/<int:id>/', views.UpdateJob, name='updatejob'),

    path('deletejob/<int:id>/', views.DeleteJob, name='deletejob'),
]
