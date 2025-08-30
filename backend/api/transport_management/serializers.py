from django.contrib.auth.models import Group
from rest_framework import serializers
from .models import Order, Waypoint, User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_id', 'username']


class WaypointSerializer(serializers.ModelSerializer):
    class Meta:
        model = Waypoint
        fields = ['waypoint_id', 'location_address', 'type', 'order']


class WaypointCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating waypoints (without order field)"""
    class Meta:
        model = Waypoint
        fields = ['location_address', 'type']


class OrderSerializer(serializers.ModelSerializer):
    waypoints = WaypointCreateSerializer(many=True, write_only=True)
    waypoint_set = WaypointSerializer(many=True, read_only=True)
    order_number = serializers.CharField(required=False, read_only=True)  

    class Meta:
        model = Order
        fields = ['order_id', 'customer_name', 'date', 'order_number', 'user', 'waypoints', 'waypoint_set']
        read_only_fields = ['order_id', 'order_number'] 

    def create(self, validated_data):
        waypoints_data = validated_data.pop('waypoints', [])
        order = Order.objects.create(**validated_data)
        
        for waypoint_data in waypoints_data:
            Waypoint.objects.create(order=order, **waypoint_data)
        
        return order

    def to_representation(self, instance):
        """Customize the output representation"""
        ret = super().to_representation(instance)
        # Replace waypoint_set with waypoints in the response
        ret['waypoints'] = ret.pop('waypoint_set', [])
        return ret


class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ['url', 'name']