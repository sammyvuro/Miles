from django.db import models

# Create your models here.
class User(models.Model):
    roles =[
        ('admin', 'admin'),
        ('chef', 'chef'),
        ('waiter','waiter')
        ('waitress', 'waitress')
    ]

    firstname = models.CharField(max_length=20, blank=False)
    lastname = models.CharField(max_length=20,blank=False)
    phonenumber = models.CharField(max_length=12)
    email = models.EmailField(max_length=254, blank=False)
    username = models.CharField(max_length=30, unique=True)
    password = models.CharField()
    role = models.Choices(roles)

    def __str__(self):
        return f'{self.lastname} is {self.role}'
    




