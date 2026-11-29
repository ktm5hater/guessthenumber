from django import forms


class GuessForm(forms.Form):
    guess = forms.IntegerField(label="Ваше число", min_value=1, max_value=100)