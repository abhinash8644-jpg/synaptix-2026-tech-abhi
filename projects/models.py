from django.db import models
from accounts.models import User

class Project(models.Model):
    company = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    required_skills = models.TextField()

    def __str__(self):
        return self.title


class Application(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)

    score = models.FloatField(default=0)
    fairness_score = models.FloatField(default=0)
    explanation = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student.username} -> {self.project.title}"