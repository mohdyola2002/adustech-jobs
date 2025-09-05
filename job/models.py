from django.db import models

# Create your models here.
# Job Model
class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Job(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    isOpen = models.BooleanField(default=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    posted_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField()
    morning_shift = models.BooleanField(default=False)
    afternoon_shift = models.BooleanField(default=False)
    evening_shift = models.BooleanField(default=False)
    night_shift = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    registration_number = models.CharField(max_length=50, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.registration_number}"

class Application(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applied_at = models.DateTimeField(auto_now_add=True)
    cover_letter = models.TextField(blank=True, null=True)
    # Status could be 'Pending', 'Reviewed', 'Accepted', 'Rejected'
    status = models.CharField(max_length=50, default='Pending')
    morning_shift = models.BooleanField(default=False)
    afternoon_shift = models.BooleanField(default=False)
    evening_shift = models.BooleanField(default=False)
    night_shift = models.BooleanField(default=False)
    level = models.IntegerField(default=100)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('student', 'job')

    def __str__(self):
        return f"{self.student} applied for {self.job}"

class Contract(models.Model):
    application = models.OneToOneField(Application, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    terms = models.TextField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    morning_shift = models.BooleanField(default=False)
    afternoon_shift = models.BooleanField(default=False)
    evening_shift = models.BooleanField(default=False)
    night_shift = models.BooleanField(default=False)

    def __str__(self):
        return f"Contract for {self.application.student} - {self.application.job}"