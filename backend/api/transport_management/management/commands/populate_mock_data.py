from django.core.management.base import BaseCommand
from api.transport_management.models import User, Order, Waypoint
from django.utils import timezone
import random
import string
import uuid

class Command(BaseCommand):
    help = 'Populates the database with mock data'

    def generate_order_number(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    def handle(self, *args, **kwargs):
        users = []
        for i in range(5):
            user = User.objects.create(
                username=f'user{i+1}'
            )
            users.append(user)
            self.stdout.write(f'Created user: {user.username}')

        for i in range(10):
            order = Order.objects.create(
                customer_name=f'Customer {i+1}',
                date=timezone.now().date(),
                order_number=self.generate_order_number(),
                user=random.choice(users)
            )

            num_waypoints = random.randint(2, 4)
            for j in range(num_waypoints):
                waypoint_type = 'PICKUP' if j == 0 else 'DELIVERY'
                Waypoint.objects.create(
                    location_address=f'Address {j+1} for Order {order.order_number}',
                    type=waypoint_type,
                    order=order
                )

            self.stdout.write(f'Created order {order.order_number} with {num_waypoints} waypoints')

        self.stdout.write(self.style.SUCCESS('Successfully populated the database with mock data'))
