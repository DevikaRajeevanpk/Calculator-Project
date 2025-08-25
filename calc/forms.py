from django import forms 

class film_form(forms.Form):
    film_name=forms.CharField(max_length=50,widget=forms.TextInput(attrs={'placeholder':'Enter film name'}))
    release_date=forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    director_name=forms.CharField(max_length=30,widget=forms.TextInput(attrs={'placeholder':'Enter director name'}))

