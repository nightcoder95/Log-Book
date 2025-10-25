from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# Create your models here.


class EntryType(models.TextChoices):
    DAILY_WORK = 'daily_work', 'Daily Work'
    GOAL_PROGRESS = 'goal_progress', 'Goal Progress'
    HELP_GIVEN = 'help_given', 'Help Given'
    LEARNING = 'learning', 'Learning'
    WIN_ACHIEVEMENT = 'win_achievement', 'Win/Achievement'
    FEEDBACK_RECEIVED = 'feedback_received', 'Feedback Received'
    LEAVE = 'leave', 'Leave'

class WorkLogEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    entry_type = models.CharField(max_length=20, choices=EntryType.choices)
    entry_date = models.DateField(default=timezone.now)
    title = models.CharField(max_length=255)
    entry_description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-entry_date', '-created_at']
        verbose_name_plural = 'Work Log Entries'
        indexes = [
            models.Index(fields=['-entry_date', 'user']),
            models.Index(fields=['entry_type', 'user']),
        ]
    
    def __str__(self):
        return f"{self.date} - {self.title}"


class WorkTodo(models.Model):
    work_log = models.ForeignKey(WorkLogEntry, on_delete=models.CASCADE, related_name='todos')
    task = models.CharField(max_length=500)
    completed = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.task