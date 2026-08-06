from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from core.models import CropListing
from core.forms import CustomUserCreationForm

User = get_user_model()

class AgriDirectTests(TestCase):
    def setUp(self):
        # Create test users
        self.farmer_user = User.objects.create_user(
            username='farmer1',
            password='testpassword123',
            role=User.FARMER,
            phone_number='9876543210'
        )
        self.buyer_user = User.objects.create_user(
            username='buyer1',
            password='testpassword123',
            role=User.BUYER,
            phone_number='9998887776'
        )
        
        # Create test listings
        self.listing_tomatoes = CropListing.objects.create(
            farmer=self.farmer_user,
            title='Organic Tomatoes',
            category='Vegetables',
            price_per_kg=40.00,
            quantity_kg=100,
            location='Kolar'
        )
        self.listing_rice = CropListing.objects.create(
            farmer=self.farmer_user,
            title='Basmati Rice',
            category='Grains',
            price_per_kg=90.00,
            quantity_kg=500,
            location='Dehradun'
        )

    def test_user_creation_and_roles(self):
        self.assertEqual(self.farmer_user.role, User.FARMER)
        self.assertEqual(self.buyer_user.role, User.BUYER)
        self.assertEqual(self.farmer_user.phone_number, '9876543210')
        self.assertEqual(str(self.farmer_user), "farmer1 (Farmer 👨🌾)")

    def test_crop_listing_fields(self):
        self.assertEqual(self.listing_tomatoes.farmer, self.farmer_user)
        self.assertEqual(self.listing_tomatoes.title, 'Organic Tomatoes')
        self.assertEqual(self.listing_tomatoes.category, 'Vegetables')
        self.assertEqual(self.listing_tomatoes.price_per_kg, 40.00)
        self.assertEqual(self.listing_tomatoes.quantity_kg, 100)
        self.assertEqual(self.listing_tomatoes.location, 'Kolar')
        self.assertEqual(str(self.listing_tomatoes), "Organic Tomatoes - farmer1")

    def test_home_view_listings_and_search(self):
        # Verify both listings show up normally
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Organic Tomatoes')
        self.assertContains(response, 'Basmati Rice')

        # Test search by title
        response = self.client.get(reverse('home') + '?q=Tomato')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Organic Tomatoes')
        self.assertNotContains(response, 'Basmati Rice')

        # Test search by category
        response = self.client.get(reverse('home') + '?q=Grains')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Basmati Rice')
        self.assertNotContains(response, 'Organic Tomatoes')

        # Test search by location
        response = self.client.get(reverse('home') + '?q=Kolar')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Organic Tomatoes')
        self.assertNotContains(response, 'Basmati Rice')

    def test_register_view_get_post(self):
        # Get registration form
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/register.html')

        # Post new user
        data = {
            'username': 'newfarmer',
            'phone_number': '1234567890',
            'role': User.FARMER,
            'password': 'StrongPassword123!',
            'password_confirm': 'StrongPassword123!',
        }
        # To bypass django usercreationform password validations or match standard UserCreationForm fields:
        # Note CustomUserCreationForm has password1 and password2 (inherited from UserCreationForm)
        post_data = {
            'username': 'newfarmer',
            'phone_number': '1234567890',
            'role': User.FARMER,
            'password1': 'StrongPassword123!',
            'password2': 'StrongPassword123!',
        }
        
        response = self.client.post(reverse('register'), post_data)
        # Should redirect to home after successful registration and auto-login
        self.assertEqual(response.status_code, 302)
        
        # Verify user is logged in
        self.assertTrue('_auth_user_id' in self.client.session)

    def test_add_crop_view_login_required(self):
        # Anonymous user should be redirected to login
        response = self.client.get(reverse('add_crop'))
        self.assertEqual(response.status_code, 302)
        self.assertTrue(reverse('login') in response.url)

        # Logged in user can access
        self.client.login(username='farmer1', password='testpassword123')
        response = self.client.get(reverse('add_crop'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'core/add_crop.html')

        # Post listing
        data = {
            'title': 'Sweet Mangoes',
            'category': 'Fruits',
            'price_per_kg': 120.00,
            'quantity_kg': 50,
            'location': 'Kolar'
        }
        response = self.client.post(reverse('add_crop'), data)
        self.assertEqual(response.status_code, 302)
        
        # Verify created
        self.assertTrue(CropListing.objects.filter(title='Sweet Mangoes').exists())
