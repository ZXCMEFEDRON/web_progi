from rest_framework import serializers

from honey.models import Group, Honey, Stock, Order, Feedback


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = "__all__"


class HoneySerializer(serializers.ModelSerializer):
    group = GroupSerializer(read_only=True)

    class Meta:
        model = Honey
        fields = ['id', 'name', 'group']


class StockSerializer(serializers.ModelSerializer):
    group = GroupSerializer(read_only=True)

    class Meta:
        model = Stock
        fields = ['id', 'name', 'group', 'count']


class OrderSerializer(serializers.ModelSerializer):
    group = GroupSerializer(read_only=True)

    class Meta:
        model = Order
        fields = ['id', 'name', 'group']


class FeedbackSerializer(serializers.ModelSerializer):
    group = GroupSerializer(read_only=True)

    class Meta:
        model = Feedback
        fields = ['id', 'name', 'group']