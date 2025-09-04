from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('browse-jobs/', views.browse_jobs_view, name='browse_jobs'),
    path('apply-job/<int:job_id>/', views.apply_job_view, name='apply_job'),
    path('applications/', views.applications_view, name='applications'),
    path('withdraw-application/<int:application_id>/', views.withdraw_application_view, name='withdraw_application'),
    path('profile/', views.profile_view, name='profile'),
    path('settings/', views.settings_view, name='settings'),
    path('update-profile/', views.update_profile_view, name='update_profile'),
    path('change-password/', views.change_password_view, name='change_password'),
    path('work-history/', views.work_history_view, name='work_history'),
]