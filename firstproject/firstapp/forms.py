from django import forms
from .models import Reservation

class ReservationForm(forms.ModelForm): # forms.ModelForm is a helper class that allows us to create a form from a Django model.
    class Meta:
        # Below is the Metadata.
        model = Reservation
        fields = '__all__'
