from django.db import models

# Create your models here.

class Job(models.Model):
    title = models.CharField(max_length=100)
    company_name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    salary = models.CharField(max_length=50)
    experience = models.CharField(max_length=50)
    job_type = models.CharField(max_length=50)
    description = models.TextField()
    posted_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title


class AddUser(models.Model):
    username = models.CharField(max_length=100, primary_key=True)
    password = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)

    def __str__(self):
        return self.username