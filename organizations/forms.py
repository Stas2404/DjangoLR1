from django import forms
from .models import Donation

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ['organization', 'title', 'target_amount', 'current_amount', 'description']