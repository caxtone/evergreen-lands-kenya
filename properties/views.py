
from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Property


def home(request):
    featured_properties = Property.objects.filter(
        status='available',
        featured=True
    )[:6]

    return render(request, 'properties/home.html', {
        'featured_properties': featured_properties
    })

def listings(request):
    properties = Property.objects.filter(status='available')

    county = request.GET.get('county', '').strip()
    town = request.GET.get('town', '').strip()
    land_type = request.GET.get('type', '').strip()
    min_price = request.GET.get('min_price', '').strip()
    max_price = request.GET.get('max_price', '').strip()

    if county:
        properties = properties.filter(county__icontains=county)

    if town:
        properties = properties.filter(town__icontains=town)

    if land_type:
        properties = properties.filter(land_type=land_type)

    if min_price:
        try:
            properties = properties.filter(price__gte=float(min_price))
        except ValueError:
            min_price = ''

    if max_price:
        try:
            properties = properties.filter(price__lte=float(max_price))
        except ValueError:
            max_price = ''

    counties = Property.objects.filter(
        status='available'
    ).values_list('county', flat=True).distinct().order_by('county')

    towns = Property.objects.filter(
        status='available'
    ).values_list('town', flat=True).distinct().order_by('town')

    return render(request, 'properties/listings.html', {
        'properties': properties,
        'selected_county': county,
        'selected_town': town,
        'selected_type': land_type,
        'min_price': min_price,
        'max_price': max_price,
        'counties': counties,
        'towns': towns,
    })
def property_detail(request, pk):
    property_item = get_object_or_404(Property, pk=pk)

    return render(request, 'properties/property_detail.html', {
        'property': property_item
    })


def locations(request):
    counties = Property.objects.filter(
        status='available'
    ).values_list('county', flat=True).distinct()

    return render(request, 'properties/locations.html', {
        'counties': counties
    })


def about(request):
    return render(request, 'properties/about.html')


def gallery(request):
    properties = Property.objects.filter(
        status='available'
    ).exclude(image='')

    return render(request, 'properties/gallery.html', {
        'properties': properties
    })


def contact(request):
    return render(request, 'properties/contact.html')
