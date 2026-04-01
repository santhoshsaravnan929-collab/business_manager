from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()

    def __str__(self):
        return self.name


class Booking(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    service = models.CharField(max_length=100)
    amount = models.FloatField()
    is_paid = models.BooleanField(default=False)
    date = models.DateTimeField()

    def __str__(self):
        return self.service
