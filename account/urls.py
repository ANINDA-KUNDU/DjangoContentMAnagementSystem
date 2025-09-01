from django.urls import path
from . import views

urlpatterns = [
    path('signup', views.signup, name = "signup"),
    path('login', views.LoginView, name = "login"),
    path('logout', views.LogoutView, name = "logout"),
    path('forgot-password', views.ForgotPassword, name = "forgot_password"),
    path('password-reset-sent/<str:reset_id>', views.PasswordResetSent, name = "password_reset_sent"),
    path('reset-password/<str:reset_id>', views.ResetPassword, name = "reset_password"),
]