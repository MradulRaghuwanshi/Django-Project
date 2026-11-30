from django import forms
from .models import Item, Type, worker


class TypeForm(forms.ModelForm):
    class Meta:
        model = Type
        fields = ['name']


class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['name', 'price', 'stock', 'image']  # Include other fields if necessary


class UploadFileForm(forms.Form):
    file = forms.FileField(required=False)


class WorkerLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)


class WorkerRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = worker
        fields = ['worker_id', 'name', 'password', 'image']
