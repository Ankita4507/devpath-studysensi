from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    FARMER = 'FARMER'
    BUYER = 'BUYER'
    
    ROLE_CHOICES = [
        (FARMER, _("Farmer 👨🌾")),
        (BUYER, _("Buyer / Consumer 🛒")),
    ]
    
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default=FARMER,
        verbose_name=_("Role")
    )
    phone_number = models.CharField(
        max_length=15,
        verbose_name=_("Phone Number")
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class CropListing(models.Model):
    CATEGORY_CHOICES = [
        ('Grains', _("Grains 🌾")),
        ('Vegetables', _("Vegetables 🥦")),
        ('Fruits', _("Fruits 🍎")),
        ('Pulses', _("Pulses 🫘")),
    ]

    farmer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='crops',
        verbose_name=_("Farmer")
    )
    title = models.CharField(
        max_length=100,
        verbose_name=_("Crop Title")
    )
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        verbose_name=_("Category")
    )
    price_per_kg = models.DecimalField(
        max_digits=7,
        decimal_places=2,
        verbose_name=_("Price per Kg (₹)")
    )
    quantity_kg = models.PositiveIntegerField(
        verbose_name=_("Quantity (Kg)")
    )
    location = models.CharField(
        max_length=100,
        verbose_name=_("Location")
    )
    image = models.ImageField(
        upload_to='crop_images/',
        blank=True,
        null=True,
        verbose_name=_("Image")
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_("Created At")
    )

    class Meta:
        verbose_name = _("Crop Listing")
        verbose_name_plural = _("Crop Listings")
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.farmer.username}"
