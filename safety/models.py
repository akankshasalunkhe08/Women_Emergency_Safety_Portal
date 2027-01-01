
from django.db import models
from django.contrib.auth.models import User


class EmergencyContact(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    contact_name = models.CharField(max_length=100)

    relationship = models.CharField(max_length=50)

    phone_number = models.CharField(max_length=15)

    email = models.EmailField(blank=True)

    def __str__(self):
        return self.contact_name
