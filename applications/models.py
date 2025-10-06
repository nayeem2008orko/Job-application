from django.db import models
class applications(models.Model):
    Name = models.CharField(max_length=100)
    date_of_birth = models.DateTimeField()
    religion = models.CharField(max_length=100)
    nationality = models.CharField(max_length=100)
    HSC = models.FloatField()
    HS_GRAD = models.IntegerField()
    major = models.CharField(max_length=100)
    gradyear = models.IntegerField()
    Email = models.EmailField()
    telephone = models.IntegerField()
    socials = models.CharField(max_length=100)
    projects = models.TextField()
    
    def __str__(self):
        return self.Name
    