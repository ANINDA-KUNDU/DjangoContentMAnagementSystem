from django.urls import path
from . import views

urlpatterns = [
    path('profile/<str:pk>', views.profile, name = "profile"),
    path('edit-profile/<str:pk>', views.edit_profile, name = "edit_profile"),
]