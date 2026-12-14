
from django.contrib import admin
from .models import Property


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'reference_number',
        'county',
        'price',
        'land_type',
        'status',
        'featured',
    )

    list_filter = (
        'county',
        'land_type',
        'status',
        'featured',
    )

    search_fields = (
        'title',
        'reference_number',
        'county',
        'town',
        'location',
    )

    list_editable = ('status', 'featured')
