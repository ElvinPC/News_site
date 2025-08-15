from django import forms
from .models import *


# class NewsForm(forms.Form):
#     title = forms.CharField(max_length=150, label='News',
#                             widget=forms.TextInput(attrs={"class": "form-control"}))

class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'context', 'photo', 'is_bool', 'category']
context = forms.CharField(label='Text', required=False, widget=forms.Textarea(attrs={
    "class": "form-control",
    "rows": 5
}))
is_bool =forms.BooleanField(label='is bool',initial=True)
category =forms.ModelChoiceField(empty_label='Categories',
                                 label='Categories',queryset=Category.objects.all(),
                                 widget=forms.Select(attrs={"class":"form-control"}))

# class SearchForm(forms.Form):
#     title = forms.CharField(max_length=150, label='Search',
#                             widget=forms.TextInput(attrs={"class": "form-control"}))
# forms.py
from django import forms

class SearchForm(forms.Form):
    title = forms.CharField(
        max_length=150,
        label='Search',
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Search by title..."
        })
    )
