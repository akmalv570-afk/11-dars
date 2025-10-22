from django import forms
from . models import Xodim

class XodimForms(forms.ModelForm):
    class Meta:
        model = Xodim
        fields = '__all__'
