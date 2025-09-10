from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

from .form import CleaningServiceRequestForm, RegisterForm
from .models import Client, CleaningSchedule


def index(request):
    return render(request, 'index.html')
def register(request):
    return render(request, 'register.html')
def register_user(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # Save user first
            Client.objects.create(
                user=user,
                name=user.username,  # Get from User model
                phone=form.cleaned_data['phone'],
                services=form.cleaned_data['services'],
                address=form.cleaned_data['address'],
                email=user.email
            )
            return redirect('success_page')  # Redirect after successful registration
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})
def manager(request):
    return render(request, 'manager.html')
def manager_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = manager()
    return render(request, 'manager.html', {'form': form})
def manage_clients(request):
    clients = Client.objects.all()
    return render(request, 'manage_clients.html', {'clients': clients})
def manage_cleanup(request):
    schedules = CleaningSchedule.objects.all()
    return render(request, 'manage_cleanup.html', {'cleaning_schedules': schedules})
def request_cleaning_service(request):
    if request.method == "POST":
        form = CleaningServiceRequestForm(request.POST)
        if form.is_valid():
            client = Client.objects.get(user=request.user)  # Get the logged-in client
            CleaningSchedule.objects.create(
                client=client,
                service_type=form.cleaned_data['service_type'],
                date=form.cleaned_data['date'],
                time=form.cleaned_data['time'],
                status='Pending'
            )
            return redirect('dashboard')
    else:
        form = CleaningServiceRequestForm()
    return render(request, 'request cleaning service.html', {'form': form})
from django.shortcuts import render, get_object_or_404
from .models import CleaningSchedule  # Import your CleaningSchedule model

def cleaning_schedule_list(request):
    """ View to display all cleaning schedules grouped by status """
    schedules = {
        'pending': CleaningSchedule.objects.filter(status='Pending'),
        'completed': CleaningSchedule.objects.filter(status='Completed'),
        'cancelled': CleaningSchedule.objects.filter(status='Cancelled'),
    }
    return render(request, 'schedule_list.html', {'schedules': schedules})

