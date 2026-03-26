from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins, viewsets


from honey.models import Honey
from honey.serializers import HoneySerializer

class HoneyViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = Honey.objects.all()
    serializer_class = HoneySerializer