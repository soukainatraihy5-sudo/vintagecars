from django import forms
from .models import Vehicule, Evenement, Intervention
from django.forms import inlineformset_factory

class VehiculeForm(forms.ModelForm):
    class Meta:
        model = Vehicule
        fields = '__all__'

EvenementFormSet = inlineformset_factory(
    Vehicule,
    Evenement,
    fields=('nom', 'type', 'date'),
    extra=1,
    can_delete=True
)

class InterventionForm(forms.ModelForm):
    class Meta:
        model = Intervention
        fields = ['type', 'cout', 'date']
