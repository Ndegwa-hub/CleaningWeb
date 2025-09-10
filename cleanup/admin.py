from django.contrib import admin

from . models import Client
from .models import CleaningSchedule

# Register your models here.
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'services', 'email')
@admin.register(CleaningSchedule)
class CleaningScheduleAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'service_type', 'date', 'time', 'status')
    list_filter = ('status', 'date')
    search_fields = ('client_name', 'service_type')