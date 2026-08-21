from django import forms
from .models import Game

class GameForm(forms.ModelForm):
    class Meta:
        model = Game
        exclude = ["cover_url"]
        exclude = ["background_url"]
        fields = '__all__'
