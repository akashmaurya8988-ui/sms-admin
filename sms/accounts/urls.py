from django.urls import path

from .views import (
    login_view,
    register_view,
    logout_view,
    profile_view,
    admin_dashboard,
    teacher_dashboard,
    student_dashboard,
)

urlpatterns = [

    # Authentication
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    # Profile
    path('profile/', profile_view, name='profile'),

    # Dashboards
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('teacher-dashboard/', teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/', student_dashboard, name='student_dashboard'),

]