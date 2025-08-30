
from rest_framework import viewsets, filters
import django_filters
import random
import string

from .models import User, Order, Waypoint
from .serializers import UserSerializer, OrderSerializer, WaypointSerializer
from django_filters.rest_framework import DjangoFilterBackend



class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class OrderFilter(django_filters.FilterSet):
    date_from = django_filters.DateFilter(field_name='date', lookup_expr='gte')
    date_to = django_filters.DateFilter(field_name='date', lookup_expr='lte')
    customer_name = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Order
        fields = ['date_from', 'date_to', 'customer_name', 'order_number']


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    filterset_class = OrderFilter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['customer_name', 'order_number']

    def generate_unique_order_number(self):
        while True:
            # Generate a random 8-character string of numbers and uppercase letters
            order_number = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            # Check if this order number already exists
            if not Order.objects.filter(order_number=order_number).exists():
                return order_number

    def perform_create(self, serializer):
        # If order_number is not provided, generate one
        if not serializer.validated_data.get('order_number'):
            order_number = self.generate_unique_order_number()
            serializer.save(order_number=order_number)
        else:
            serializer.save()

    def get_queryset(self):
        queryset = Order.objects.prefetch_related('waypoint_set').all()
        user_id = self.request.query_params.get('user_id')
        if user_id:
            queryset = queryset.filter(user_id=user_id)
        return queryset


class WaypointViewSet(viewsets.ModelViewSet):
    queryset = Waypoint.objects.all()
    serializer_class = WaypointSerializer

    def get_queryset(self):
        queryset = Waypoint.objects.all()
        order_id = self.request.query_params.get('order_id')
        if order_id:
            queryset = queryset.filter(order_id=order_id)
        return queryset