from django.db import models

# Create your models here.
class UserProfile(models.Models):
    class Gender(models.TextChoices):
            MALE="M","Male"
            FEMALE="F","Female"
            gender= models.CharField(max_length=1,choices= Gender.choices)
    password=models.CharField(max_length=30)
    date_of_birth=models.DateField(null=True,blank=True)
    occupation=models.CharField(max_length=25) 
    def str(self):
      return self.occupation