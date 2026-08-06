from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, CropListing

class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'role', 'phone_number', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role', 'phone_number')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('role', 'phone_number')}),
    )

@admin.register(CropListing)
class CropListingAdmin(admin.ModelAdmin):
    list_display = ['title', 'farmer', 'category', 'price_per_kg', 'quantity_kg', 'location', 'created_at']
    list_filter = ['category', 'location', 'created_at']
    search_fields = ['title', 'location', 'farmer__username']

admin.site.register(User, CustomUserAdmin)
