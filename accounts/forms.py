from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile
class ProfileForm(forms.Form):
    full_name = forms.CharField(max_length=100)
    email = forms.EmailField()
    phone = forms.RegexField(r'^\+?[\d ]{10,15}$')
    def __init__(self, *a, user=None, **kw):
        super().__init__(*a, **kw); self.user = user
    def clean_email(self):
        e = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=e).exclude(pk=self.user.pk).exists():
            raise forms.ValidationError('This email is already registered.')
        return e
    def save(self):
        d, u = self.cleaned_data, self.user
        u.first_name, u.email = d['full_name'], d['email']; u.save()
        Profile.objects.update_or_create(user=u, defaults={'phone': d['phone']})
class RegisterForm(UserCreationForm):
    full_name = forms.CharField(max_length=100)
    email = forms.EmailField(max_length=150)
    phone = forms.RegexField(r'^\+?[\d ]{10,15}$')
    field_order = ['full_name', 'email', 'phone', 'password1', 'password2']
    class Meta:
        model = User
        fields = []
    def clean_email(self):
        e = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=e).exists() or User.objects.filter(username=e).exists():
            raise forms.ValidationError('This email is already registered.')
        return e
    def save(self):
        d = self.cleaned_data
        u = User.objects.create_user(d['email'], d['email'], d['password1'], first_name=d['full_name'])
        Profile.objects.create(user=u, phone=d['phone'])
        return u
