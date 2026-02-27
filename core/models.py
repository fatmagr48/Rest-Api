from django.db import models

class Project(models.Model):
    name = models.CharField(max_length=200)
    repository_url = models.URLField()
    current_version = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name