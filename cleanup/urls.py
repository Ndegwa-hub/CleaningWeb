from django.urls import path

from cleanup import views
from cleanup.views import manage_clients, request_cleaning_service
from .views import manage_cleanup

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('register_user/', views.register_user, name='register_user'),
    path('manager/', views.manager, name='manager'),
    path('clients/', manage_clients, name='manage_clients'),
    path('manage-cleanup/', manage_cleanup, name='manage_cleanup'),
    path('request-cleaning/', request_cleaning_service, name='request_cleaning'),

]