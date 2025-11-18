from django.contrib import admin
from .models import items
from .models import home_items


@admin.register(items)
class ItemsAdmin(admin.ModelAdmin):
    list_display = ('id', 'item_code', 'name', 'qty', 'sub_total', 'total')
    search_fields = ('name', 'item_code')
    list_filter = ('qty',)


@admin.register(home_items)
class home_itemsAdmin(admin.ModelAdmin):
    list_display = ('id', 'item_code', 'name', 'qty', 'sub_total', 'total')
    search_fields = ('name', 'item_code')
    list_filter = ('qty',)
