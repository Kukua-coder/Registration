from django.db import models
#made a comment
# Create your models here.

class User(models.Model):
    f_name= models.CharField(max_length=50,blank= False, null= False)
    l_name= models.CharField(max_length=50, blank= False, null= False)
    username= models. CharField(max_length=50, blank= False)
    email= models.EmailField(unique=True)
    tele= models.CharField(max_length= 20)

    class Gender(models.TextChoices):
          MALE="M","Male"
          FEMALE="F","Female"
    gender= models.CharField(max_length=1,choices= Gender.choices)
    password=models.CharField(max_length=30)
    date_of_birth=models.DateField(null=True,blank=True)
    occupation=models.CharField(max_length=25) 
  
    def __str__(self):
        return self.f_name + " " + self.l_name
