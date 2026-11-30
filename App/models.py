from django.db import models

# Create your models here.

class User(models.Model):
    f_name= models.CharField(max_length=50,blank= False, null= False)
    l_name= models.CharField(max_length=50, blank= False, null= False)
    username= models. CharField(max_length=50, blank= False)
    email= models.EmailField(unique=True)
    tele= models.CharField(max_length= 20)


    def __str__(self):
        return self.name
