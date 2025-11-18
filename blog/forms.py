from django import forms
from .models import Comments
from captcha.fields import CaptchaField


class ConmmentForm(forms.ModelForm):
    class Meta:
        model=Comments
        fields=['post','name','email','subject','message']