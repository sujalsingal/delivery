from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Delivery(models.Model):
    delivery_id = models.AutoField(primary_key=True)
    customer_name = models.CharField(max_length=100)
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    delivery_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Delivery {self.delivery_id} to {self.customer_name}"
class DeliveryItem(models.Model):
    delivery = models.ForeignKey(Delivery, related_name='items', on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    price_per_item = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.quantity} x {self.item_name} for Delivery {self.delivery.delivery_id}"
class DeliveryStatus(models.Model):
    delivery = models.ForeignKey(Delivery, related_name='status_updates', on_delete=models.CASCADE)
    status = models.CharField(max_length=50)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Status '{self.status}' for Delivery {self.delivery.delivery_id} at {self.updated_at}"
class DeliveryUser(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    delivery = models.ForeignKey(Delivery, related_name='users', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.username} assigned to Delivery {self.delivery.delivery_id}"
class DeliveryAddress(models.Model):

    delivery = models.ForeignKey(Delivery, related_name='addresses', on_delete=models.CASCADE)
    address_line1 = models.CharField(max_length=255)
    address_line2 = models.CharField(max_length=255, blank=True, null=True)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    postal_code = models.CharField(max_length=20)

    def __str__(self):
        return f"Address for Delivery {self.delivery.delivery_id}: {self.address_line1}, {self.city}"
