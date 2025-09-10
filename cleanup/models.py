from django.db import models

# models
class Client(models.Model):
    name = models.CharField(max_length=100)
    phone = models.IntegerField()
    services = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    email = models.EmailField()
    def __str__(self):
        return f"{self.name} {self.phone} {self.services} {self.address} {self.email}"
class Service(models.Model):
    name = models.CharField(max_length=100)
    phone = models.IntegerField()
    services = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    email = models.EmailField()
    def __str__(self):
        return f"{self.name} {self.phone} {self.services} {self.address} {self.email}"


class CleaningSchedule(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    client_name = models.CharField(max_length=100)
    service_type = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.client_name} - {self.service_type}"