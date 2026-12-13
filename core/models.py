
from django.db import models


class Project(models.Model):

    STATUS_CHOICES = [
        ("completed", "Completed"),
        ("in_progress", "In Development"),
    ]

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=250)
    description = models.TextField()
    technologies = models.CharField(max_length=500)

    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="completed"
    )

    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "-created_at"]

    def __str__(self):
        return self.title


class Skill(models.Model):

    category = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    proficiency = models.PositiveIntegerField(default=80)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.category} - {self.name}"


class Education(models.Model):

    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=250)
    specialization = models.CharField(max_length=200)
    passing_year = models.CharField(max_length=20)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.degree

class ContactMessage(models.Model):

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"
