from django.db import models

class Car(models.Model):
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='cars/')
    is_sold = models.BooleanField(default=False) # Fulfills "mark cars as sold"

    def __str__(self):
        return f"{self.make} {self.model} - ${self.price}"

class Enquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Enquiry from {self.name}"

class TestDrive(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField()
    preferred_date = models.DateField()

    def __str__(self):
        return f"Test Drive: {self.car.make} {self.car.model} by {self.customer_name}"