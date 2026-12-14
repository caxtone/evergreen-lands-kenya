
from django.db import models


class Property(models.Model):

    LAND_TYPES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
        ('agricultural', 'Agricultural'),
        ('investment', 'Investment'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('reserved', 'Reserved'),
        ('sold', 'Sold'),
    ]

    DOCUMENT_STATUS = [
        ('not_reviewed', 'Not yet reviewed'),
        ('available', 'Documents available for review'),
        ('reviewed', 'Reviewed by seller'),
    ]

    title = models.CharField(max_length=200)

    reference_number = models.CharField(
        max_length=50,
        unique=True
    )

    county = models.CharField(max_length=100)

    town = models.CharField(max_length=100)

    location = models.CharField(max_length=200)

    plot_size = models.CharField(max_length=100)

    price = models.DecimalField(
        max_digits=15,
        decimal_places=2
    )

    land_type = models.CharField(
        max_length=30,
        choices=LAND_TYPES
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to='properties/',
        blank=True,
        null=True
    )

    document_status = models.CharField(
        max_length=30,
        choices=DOCUMENT_STATUS,
        default='not_reviewed'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='available'
    )

    featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.reference_number}"
