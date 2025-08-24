from django.contrib import admin
from .models import Job, Department, Student, Application, Contract

# Register your models here.

admin.site.register(Job)
admin.site.register(Department)
admin.site.register(Student)
admin.site.register(Application)
admin.site.register(Contract)