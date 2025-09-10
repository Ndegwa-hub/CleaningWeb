from logging import Manager

from django import forms
from .models import Client
from .models import CleaningSchedule


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'address']

class RegisterForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'address']
class ManagerForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['name', 'email', 'phone', 'address']
class CleaningServiceRequestForm(forms.ModelForm):
    class Meta:
        model = CleaningSchedule
        fields = ['client_name', 'service_type', 'date', 'time']