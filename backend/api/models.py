from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100) # Deep Learning, Web, etc.
    description = models.TextField()
    github_url = models.URLField()
    tech_stack = models.CharField(max_length=300) # e.g. "React, Django, PostgreSQL"
    is_featured = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    solution = models.TextField()
    live_demo_link = models.URLField(blank=True, null=True)
    icon_name = models.CharField(max_length=50, default="code")
    card_color = models.CharField(max_length=20, default="#38bdf8")

    def __str__(self):
        return self.title

class DashboardStat(models.Model):
    label = models.CharField(max_length=100)
    value = models.CharField(max_length=50)
    icon = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.label}: {self.value}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name}"