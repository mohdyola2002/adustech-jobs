from django.contrib import admin
# Import the Job model
from .models import Job

# Register your models here.

# Register the Job model with the admin site
# This allows the Job model to be managed through the Django admin interface.
admin.site.register(Job)