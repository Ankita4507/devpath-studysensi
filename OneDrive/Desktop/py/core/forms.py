from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.utils.translation import gettext_lazy as _
from .models import User, CropListing

class CustomUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=User.ROLE_CHOICES,
        widget=forms.Select(attrs={
            'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300'
        }),
        label=_("Role"),
        initial=User.FARMER
    )
    phone_number = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300',
            'placeholder': _("Enter WhatsApp phone number (e.g., 9876543210)")
        }),
        label=_("WhatsApp Phone Number")
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('role', 'phone_number',)

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        clean_num = ''.join(c for c in phone_number if c.isdigit())
        if len(clean_num) < 10:
            raise forms.ValidationError(_("Please enter a valid phone number with at least 10 digits."))
        return clean_num


class CropListingForm(forms.ModelForm):
    class Meta:
        model = CropListing
        fields = ['title', 'category', 'price_per_kg', 'quantity_kg', 'location', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300',
                'placeholder': _("e.g. Organic Tomatoes")
            }),
            'category': forms.Select(attrs={
                'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300'
            }),
            'price_per_kg': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300',
                'placeholder': _("Price in ₹ per Kg"),
                'step': '0.01'
            }),
            'quantity_kg': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300',
                'placeholder': _("Available quantity in Kg")
            }),
            'location': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300',
                'placeholder': _("e.g. Kolar, Karnataka")
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'w-full px-4 py-3 bg-white/10 border border-white/20 rounded-xl text-white focus:outline-none focus:ring-2 focus:ring-emerald-400 transition-all duration-300 file:mr-4 file:py-2 file:px-4 file:rounded-xl file:border-0 file:text-sm file:font-semibold file:bg-emerald-500 file:text-white hover:file:bg-emerald-600'
            }),
        }
