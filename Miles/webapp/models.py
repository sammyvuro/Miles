from django.db import models

class Cake(models.Model):

    FLAVOUR_CHOICES = [
        ('banana', 'Banana'),
        ('chocolate', 'Chocolate'),
        ('vanilla', 'Vanilla'),
        ('carrot', 'Carrot'),
    ]

    CAKE_TYPE_CHOICES = [
        ('birthday', 'Birthday Cake'),
        ('valentine', 'Valentine Cake'),
        ('gift', 'Gift Cake'),
        ('congratulation', 'Congratulation Cake'),
    ]

    name = models.CharField(max_length=100)
    flavour = models.CharField(max_length=20, choices=FLAVOUR_CHOICES)
    cake_type = models.CharField(max_length=20, choices=CAKE_TYPE_CHOICES)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to='cakes/')

    def __str__(self):
        return f"{self.name} | {self.flavour} | {self.cake_type}"


class AboutUs(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    image = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.title


class Contact(models.Model):
    firstname = models.CharField(max_length=30)
    lastname = models.CharField(max_length=30)
    position = models.CharField(max_length=40)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    whatsapp = models.CharField(max_length=15)
    image = models.ImageField(upload_to='contacts/')

    def __str__(self):
        return f"{self.firstname} {self.lastname}"
