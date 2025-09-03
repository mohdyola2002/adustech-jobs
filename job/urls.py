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
]