from django.db import models

# Create your models here.

class Task(models.Model):
    title = models.CharField(max_length=200)  # Task name
    completed = models.BooleanField(default=False)  # Done or not

    def __str__(self):
        return self.title
