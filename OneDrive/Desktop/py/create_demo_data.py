import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from core.models import CropListing

User = get_user_model()

def create_demo():
    print("Creating demo users...")
    # Admin Superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123', phone_number='0000000000')
        print("- Superuser 'admin' created (password: admin123)")
    else:
        print("- Superuser 'admin' already exists")

    # Farmer
    farmer, created = User.objects.get_or_create(
        username='farmer_john',
        defaults={
            'email': 'john@example.com',
            'role': User.FARMER,
            'phone_number': '9876543210'
        }
    )
    if created:
        farmer.set_password('farmer123')
        farmer.save()
        print("- Farmer 'farmer_john' created (password: farmer123)")
    else:
        print("- Farmer 'farmer_john' already exists")

    # Buyer
    buyer, created = User.objects.get_or_create(
        username='buyer_bob',
        defaults={
            'email': 'bob@example.com',
            'role': User.BUYER,
            'phone_number': '9998887776'
        }
    )
    if created:
        buyer.set_password('buyer123')
        buyer.save()
        print("- Buyer 'buyer_bob' created (password: buyer123)")
    else:
        print("- Buyer 'buyer_bob' already exists")

    print("\nCreating demo listings...")
    # Listings
    listings = [
        {
            'title': 'Organic Tomatoes',
            'category': 'Vegetables',
            'price_per_kg': 45.00,
            'quantity_kg': 200,
            'location': 'Kolar, Karnataka'
        },
        {
            'title': 'Basmati Rice',
            'category': 'Grains',
            'price_per_kg': 95.00,
            'quantity_kg': 1000,
            'location': 'Dehradun, Uttarakhand'
        },
        {
            'title': 'Fresh Apples',
            'category': 'Fruits',
            'price_per_kg': 180.00,
            'quantity_kg': 150,
            'location': 'Shimla, Himachal Pradesh'
        },
        {
            'title': 'Red Lentils / Masoor Dal',
            'category': 'Pulses',
            'price_per_kg': 110.00,
            'quantity_kg': 350,
            'location': 'Indore, Madhya Pradesh'
        }
    ]

    for item in listings:
        obj, created = CropListing.objects.get_or_create(
            farmer=farmer,
            title=item['title'],
            defaults={
                'category': item['category'],
                'price_per_kg': item['price_per_kg'],
                'quantity_kg': item['quantity_kg'],
                'location': item['location']
            }
        )
        if created:
            print(f"- Listing '{item['title']}' created")
        else:
            print(f"- Listing '{item['title']}' already exists")

if __name__ == '__main__':
    create_demo()
