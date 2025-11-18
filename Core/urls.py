from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import itemsViewSet, home_itemsViewSet

router = DefaultRouter()
router.register(r'items', itemsViewSet, basename='items')
router.register(r'home_items', home_itemsViewSet, basename='home_items')


urlpatterns = [
    path('', include(router.urls)),
]
