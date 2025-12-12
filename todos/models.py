from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    # 1. Define the Priority Options (stored value, human readable value)
    PRIORITY_CHOICES = [
        ('H', 'High 🔴'),
        ('M', 'Medium 🟡'),
        ('L', 'Low 🟢'),
    ]

    # 2. Link to the User (If user is deleted, delete their tasks too -> CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # 3. The Task Details
    title = models.CharField(max_length=200)
    
    # 4. The Priority Field using the choices above
    priority = models.CharField(max_length=1, choices=PRIORITY_CHOICES, default='M')
    
    # 5. The Boolean Logic (The "Twist" of this project)
    is_complete = models.BooleanField(default=False)
    
    # 6. When is it due?
    due_date = models.DateField()

    def __str__(self):
        return self.title