from django.db import models

# Create your models here.
class TaskModel(models.Model):
    title = models.CharField(max_length=125)
    desc = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)

class CompletedModel(models.Model):
    title = models.CharField(max_length=125)
    desc = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)

class DeletedModels(models.Model):
    title = models.CharField(max_length=125)
    desc = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)
    last_modified = models.DateTimeField(auto_now=True)

    