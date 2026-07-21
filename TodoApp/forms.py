from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            "title",
            "description",
            "completed",
            "due_date",
        ]

        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "Enter task title"
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "Enter task description"
                }
            ),
            "completed": forms.CheckboxInput(),
            "due_date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            ),
        }

        labels = {
            "title": "Task Title",
            "description": "Description",
            "completed": "Completed",
            "due_date": "Due Date",
        }