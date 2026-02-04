from django import forms
from .models import User

class RegisterationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password = forms.CharField(widget=forms.PasswordInput)
    class meta:
        model = User
        fields =['username', 'email', 'phonenumber', 'firstname', 'lastname']

    '''
    
    the function cleans the email, by first checking for
    its existance and raises an error if it does exist
    and if it does not exist, it returns the email

    '''

    def clean_email(self):
        email = self.cleaned_data.get(email)
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('email already exist!')
        return email
    
    '''
    the functions checks for the username in the database,
    and if the username exists, denies the user from creating 
    and accountwith the same username and raises a validation 
    error. ensuring that no single username gets to be used by
    diffferent users simultaneously in the database.
    '''
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Username is  not available')
        return username.lower()
    
    '''
    This funtions ensures that when users are registrating
    on the application for the first time, the entered
    passwords should maatch. and that is the confiirmation
    password and the real password
    
    '''
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')

        if password != password_confirm:
            raise forms.ValidationError('Password did not match')
        
        return cleaned_data
    
    '''
    this functions handles cleaning the phone
    numbers restricting users to only 
    enter digits not any other special characters

    
    '''
    
    def clean_phonenumber(self):
        phonenumber = self.cleaned_data.get('phonenumber')
        if phonenumber and not phonenumber.isdigit():
            raise forms.ValidationError('Phone number should only be numbers and not letters or other special characters!')
        return phonenumber
    
    '''
    
    The function ensures that the password gets haashed before it is stored in the database

    '''
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user
