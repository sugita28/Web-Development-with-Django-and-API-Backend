from rest_framework import viewsets
from Core.models import items
from Core.models import home_items
from Core.searilizers import itemSerializer
from Core.searilizers import home_itemSerializer

class itemsViewSet(viewsets.ModelViewSet):
    queryset = items.objects.all()
    serializer_class = itemSerializer

class home_itemsViewSet(viewsets.ModelViewSet):
    queryset = home_items.objects.all()
    serializer_class = home_itemSerializer

