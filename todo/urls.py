from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),  # root URL shows tasks
    path('register/', views.register_user, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('update-profile/', views.update_profile, name='update_profile'),
]
