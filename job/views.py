from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from .models import Department, Student, Job, Application, Contract

def landing_page(request):
    return render(request, 'job/landing.html')

def register_view(request):
    departments = Department.objects.all()
    
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        registration_no = request.POST.get('registration_no')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        department = request.POST.get('department')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Fetch department object
        try:
            department = Department.objects.get(id=department)
        except Department.DoesNotExist:
            messages.error(request, 'Selected department does not exist.')
            return render(request, 'job/register.html', {'departments': departments})

        
        # Validation
        if not email or not first_name or not last_name or not registration_no or not phone or not department:
            messages.error(request, 'Name, Email, Registration No, Phone and department fields are required.')
            return render(request, 'job/register.html', {'departments': departments})
        
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'job/register.html', {'departments': departments})
        
        if len(password1) < 6:
            messages.error(request, 'Password must be at least 6 characters long.')
            return render(request, 'job/register.html', {'departments': departments})
        
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, 'Please enter a valid email address.')
            return render(request, 'job/register.html', {'departments': departments})
        
        # Check if username already exists
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Username already exists. Please choose a different one.')
            return render(request, 'job/register.html', {'departments': departments})
        
        # Check if email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'job/register.html', {'departments': departments})
        
        # Create user
        try:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )

            student = Student.objects.create(
                first_name=first_name,
                last_name=last_name,
                registration_number=registration_no,
                email=email,
                phone=phone,
                department=department
            )
            
            messages.success(request, f'Account created successfully for {email}! Please log in.')
            return redirect('login')
            
        except Exception as e:
            messages.error(request, 'An error occurred while creating your account. Please try again.')
            return render(request, 'job/register.html', {'departments': departments})
    
    return render(request, 'job/register.html', {'departments': departments})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if not username or not password:
            messages.error(request, 'Please fill in all fields.')
            return render(request, 'job/login.html')
        
        # Authenticate using Django's built-in authentication system
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            
            # Check if user is admin/staff and redirect accordingly
            if user.is_staff or user.is_superuser:
                messages.success(request, f'Welcome back, Admin {user.username}!')
                # Redirect to admin dashboard or next page
                next_page = request.GET.get('next', '/admin/')
                return redirect(next_page)
            else:
                student = Student.objects.filter(email=user.email).first()
                if not student:
                    messages.error(request, 'Invalid login. Please contact support.')
                    logout(request)
                    return redirect('login')
                
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                # Redirect to student dashboard
                next_page = request.GET.get('next', 'dashboard')
                return redirect(next_page)
        else:
            messages.error(request, 'Invalid username or password. Please try again.')
    
    return render(request, 'job/login.html')

def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('landing')

@login_required
def dashboard_view(request):
    # Get the student record for the authenticated user
    try:
        student = Student.objects.get(email=request.user.email)
    except Student.DoesNotExist:
        messages.error(request, 'Invalid request.')
        logout(request)
        return redirect('login')
    
    # Get available jobs (open jobs only)
    available_jobs = Job.objects.filter(isOpen=True)
    jobs_count = available_jobs.count()
    
    # Get student's applications count
    applications_count = 0
    accepted_jobs_count = 0
    
    if student:
        applications_count = Application.objects.filter(student=student).count()
        # Get accepted jobs count from contracts
        accepted_jobs_count = Contract.objects.filter(application__student=student).count()
    
    context = {
        'available_jobs': available_jobs,
        'jobs_count': jobs_count,
        'applications_count': applications_count,
        'accepted_jobs_count': accepted_jobs_count,
    }
    
    return render(request, 'job/dashboard.html', context)

@login_required
def browse_jobs_view(request):
    # Get the student record for the authenticated user
    try:
        student = Student.objects.get(email=request.user.email)
    except Student.DoesNotExist:
        messages.error(request, 'Invalid request.')
        logout(request)
        return redirect('login')
    
    # Get all available jobs
    jobs = Job.objects.filter(isOpen=True)
    
    # Get search parameters
    search_query = request.GET.get('search', '')
    department_filter = request.GET.get('department', '')
    
    # Apply search filter
    if search_query:
        jobs = jobs.filter(title__icontains=search_query)
    
    # Apply department filter
    if department_filter:
        jobs = jobs.filter(department_id=department_filter)
    
    # Get all departments for filter dropdown
    departments = Department.objects.all()
    
    context = {
        'jobs': jobs,
        'departments': departments,
        'search_query': search_query,
        'department_filter': department_filter,
    }
    
    return render(request, 'job/browse_jobs.html', context)

@login_required
def apply_job_view(request, job_id):
    # Get the student record for the authenticated user
    try:
        student = Student.objects.get(email=request.user.email)
    except Student.DoesNotExist:
        messages.error(request, 'Invalid request.')
        logout(request)
        return redirect('login')
    
    # Get the job
    job = get_object_or_404(Job, id=job_id, isOpen=True)
    
    # Check if student already applied for this job
    existing_application = Application.objects.filter(student=student, job=job).first()
    if existing_application:
        messages.warning(request, f'You have already applied for {job.title}.')
        return redirect('browse_jobs')
    
    if request.method == 'POST':
        cover_letter = request.POST.get('cover_letter', '').strip()
        level = request.POST.get('level', 100)
        
        # Get selected shifts
        morning_shift = request.POST.get('morning_shift') == 'on'
        afternoon_shift = request.POST.get('afternoon_shift') == 'on'
        evening_shift = request.POST.get('evening_shift') == 'on'
        night_shift = request.POST.get('night_shift') == 'on'
        
        # Validate that at least one shift is selected if job has shifts
        if (job.morning_shift or job.afternoon_shift or job.evening_shift or job.night_shift):
            if not any([morning_shift, afternoon_shift, evening_shift, night_shift]):
                messages.error(request, 'Please select at least one shift.')
                context = {'job': job, 'student': student}
                return render(request, 'job/apply_job.html', context)
        
        try:
            # Create application
            application = Application.objects.create(
                student=student,
                job=job,
                cover_letter=cover_letter,
                level=int(level),
                morning_shift=morning_shift,
                afternoon_shift=afternoon_shift,
                evening_shift=evening_shift,
                night_shift=night_shift,
            )
            
            messages.success(request, f'Your application for {job.title} has been submitted successfully!')
            return redirect('browse_jobs')
            
        except Exception as e:
            messages.error(request, 'An error occurred while submitting your application. Please try again.')
            
    context = {
        'job': job,
        'student': student,
    }
    
    return render(request, 'job/apply_job.html', context)
