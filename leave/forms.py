from django import forms
from django.contrib.auth.models import User
from .models import LeaveRequest


# -----------------------
# REGISTER FORM
# -----------------------
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password', 'email']


# -----------------------
# LEAVE REQUEST FORM
# -----------------------
class LeaveRequestForm(forms.ModelForm):

    class Meta:
        model = LeaveRequest
        fields = ['reason_choice', 'custom_reason', 'start_date', 'end_date']