from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class Agent(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    linkedin = models.CharField(max_length=100)
    sales = models.IntegerField()
    email = models.EmailField()
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} {self.surname}"

class Characteristic(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()

    def __str__(self):
        return f"{self.name} {self.price}"

class Property(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=1000)
    area = models.DecimalField(max_digits=10, decimal_places=2)
    date_added = models.DateField()
    image = models.ImageField(upload_to='property_images', blank=True, null=True)
    reserved = models.BooleanField(default=False)
    sold = models.BooleanField(default=False)

    agents = models.ManyToManyField(Agent)
    characteristics = models.ManyToManyField(Characteristic)

    def __str__(self):
        return self.name

    def get_price(self):
        price = 0
        for c in self.characteristics.all():
            price += c.price
        return price

    def set_sold_status(self, sold):
        self.sold = sold
        if sold == True:
            agents = self.agents.all()
            for agent in agents:
                agent.sales += 1
                agent.save()