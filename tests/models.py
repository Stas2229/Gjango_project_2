from django.db import models

# Create your models here.


class Tasks(models.Model):
    class Status(models.TextChoices):
        PROCESSING = ("processing","Processing")
        COMPLETE = ("complete","Complete")
        POSTPONED = ("postponed","Postponed")

    name = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(choices=Status.choices, default=Status.PROCESSING,max_length=20)
    user_name = models.CharField(max_length=100)
