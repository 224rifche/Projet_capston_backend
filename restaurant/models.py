from django.db import models

class Booking(models.Model):
    Id = models.AutoField(primary_key=True)
    Name = models.CharField(max_length=100)
    No_of_guests = models.IntegerField()
    BookingDate = models.DateField()
    
    
    

class MenuItem(models.Model):
    Id = models.AutoField(primary_key=True)
    Title = models.CharField(max_length=255)
    Price = models.DecimalField(max_digits=10, decimal_places=2)
    Inventory = models.IntegerField()