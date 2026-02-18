from django.urls import path
from . import views

app_name = 'App'

urlpatterns = [
    path('', views.home_page, name='home'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('add-student/', views.add_student, name='add_student'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),
]
