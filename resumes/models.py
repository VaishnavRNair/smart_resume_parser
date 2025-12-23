from django.db import models

class ResumeUpload(models.Model):
    file = models.FileField(upload_to='uploads/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    original_filename = models.CharField(max_length=255, blank=True)

class ParsedResume(models.Model):
    resume = models.OneToOneField(ResumeUpload, on_delete=models.CASCADE)
    name = models.CharField(max_length=255, blank=True)
    email = models.CharField(max_length=255, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    skills = models.JSONField(default=list)
    education = models.TextField(blank=True)
    experience = models.TextField(blank=True)
