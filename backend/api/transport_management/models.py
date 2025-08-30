import uuid
from django.db import models


class User(models.Model):
    user_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(max_length=40)

    def __str__(self):
        return self.username

    class Meta:
        db_table = 'user'

class Order(models.Model):
    order_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    customer_name = models.CharField(max_length=40)
    date = models.DateField()
    order_number = models.CharField(max_length=255)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.order_number} - {self.customer_name}"

    class Meta:
        db_table = 'order'

class Waypoint(models.Model):
    WAYPOINT_TYPES = [
        ('PICKUP', 'Pickup'),
        ('DELIVERY', 'Delivery'),
    ]

    waypoint_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    location_address = models.CharField(max_length=255)
    type = models.CharField(max_length=10, choices=WAYPOINT_TYPES)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.type} - {self.location_address}"

    class Meta:
        db_table = 'waypoint'
