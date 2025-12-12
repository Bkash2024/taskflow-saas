from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        # We only ask for these 3 fields. 
        # We don't ask for 'user' (we set that automatically) 
        # or 'is_complete' (that starts as False).
        fields = ['title', 'priority', 'due_date']
        
        # This adds a calendar picker for the date
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-control'}),
        }
        