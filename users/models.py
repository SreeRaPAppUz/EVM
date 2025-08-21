from django.db import models
from django.contrib.auth.models import User
import uuid

class Event(models.Model):
    EVENT_TYPES = [
        ('Marriage', 'Marriage'),
        ('Dance Show', 'Dance Show'),
        ('Birthday Party', 'Birthday Party'),
        ('Corporate Event', 'Corporate Event'),
    ]
    
    STATUS_CHOICES = [
        ('Scheduled', 'Scheduled'),
        ('Cancelled', 'Cancelled'),
        ('Completed','Completed')
    ]
    
    name = models.CharField(max_length=255)
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=255)
    equipment = models.TextField(help_text="Equipment details")
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='events')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Scheduled')
    receipt_number = models.CharField(max_length=50, unique=True, editable=False, default=uuid.uuid4)  # Unique receipt number

    def __str__(self):
        return f"{self.name} - {self.event_type}"
