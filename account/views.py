from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.core.mail import EmailMessage
from django.conf import settings
from .models import PasswordReset
from django.utils import timezone
from userprofile.models import Profile
from django.contrib.auth.decorators import login_required

# Create your views here.


def signup(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user_data_has_error = False
        
        if User.objects.filter(username = username).exists():
            user_data_has_error = True
            messages.error(request, 'This username is already taken.')
        
        if User.objects.filter(email = email).exists():
            user_data_has_error = True
            messages.error(request, 'This Email already is existed')
        
        if len(password)<5:
            user_data_has_error = True
            messages.error(request, 'The password must be atleast 5 characters long')
        
        if user_data_has_error:
            return redirect('signup')
        else:
            user = User.objects.create_user(
                first_name = first_name,
                last_name = last_name,
                username = username,
                email = email,
                password = password
            )
            Profile.objects.create(user = user, first_name = first_name, last_name = last_name, username = username)
            messages.success(request, 'The account has been created successfully.')
    return render(request, 'account/signup.html')


def LoginView(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(username = username, password = password)
        
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'There is error in your credentials.')
    return render(request, 'account/login.html')


def LogoutView(request):
    logout(request)
    return redirect('home')


def ForgotPassword(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        
        try:
            user = User.objects.get(email=email)
            new_password_reset = PasswordReset(user = user)
            new_password_reset.save()
            
            password_reset_url = reverse('reset_password', kwargs = {'reset_id': new_password_reset.reset_id})
            full_password_rest_url = f'{request.scheme}://{request.get_host()}{password_reset_url}'
            
            email_body = f'Reset your password using the link below:\n\n\n{full_password_rest_url}'
            email_message = EmailMessage(
                'Reset Your Password',
                email_body,
                settings.EMAIL_HOST_USER,
                [email]
            )
            email_message_fail_silently = True
            email_message.send()
            
            return redirect('password_reset_sent', reset_id=new_password_reset.reset_id)
            
        except User.DoesNotExist:
            messages.error(request, f'No user Email "{email} " is found')
    return render(request, 'account/forgot_password.html')

def PasswordResetSent(request, reset_id):
    if PasswordReset.objects.filter(reset_id=reset_id).exists():
        return render(request, 'account/password_reset_sent.html')
    else:
        messages.error(request, 'Invalid reset Id')
        return redirect('forgot-password')
    

def ResetPassword(request, reset_id):
    try:
        password_reset_id = PasswordReset.objects.get(reset_id=reset_id)
        
        if request.method == 'POST':
            password = request.POST.get('password')
            confirm_password = request.POST.get('confirm_password')
            
            password_have_error = False
            
            if password!=confirm_password:
                password_have_error = True
                messages.error(request, 'The confirm passwordc does not match')
            
            if len(password)< 5:
                messages.error(request, 'The length of the password must be atleast five characters.')
            
            expiration_time = password_reset_id.created_when + timezone.timedelta( minutes = 10)
            if timezone.now()> expiration_time:
                password_have_error = True
                messages.error(request, 'The link has expired.')
                password_reset_id.delete()
            
            if not password_have_error:
                user = password_reset_id.user
                user.set_password(password)
                user.save()
                password_reset_id.delete()
                messages.success(request, 'Password Reset Have been successful.')
                return redirect('login')
            else:
                return redirect('reset_password', reset_id=reset_id)                
    except PasswordReset.DoesNotExist:
        messages.error(request, 'Invalid Reset Id')
        return redirect('forot_password')
    return render(request, 'account/reset_password.html')
     