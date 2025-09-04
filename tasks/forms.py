from django import forms

from .models import TaskModel

class CreateTask(forms.ModelForm):
    class Meta:
        model = TaskModel
        fields = ['title', 'is_done']
