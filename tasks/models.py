from django.db import models

# Create your models here.
class TaskModel(models.Model):
    title = models.TextField(max_length=150)
    is_done = models.BooleanField(default=False)

    def __str__(self):
        return self.title
