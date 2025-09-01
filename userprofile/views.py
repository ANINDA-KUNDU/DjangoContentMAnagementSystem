from django.shortcuts import render, redirect
from .models import Profile
from core.models import Post
from django.contrib import messages
# Create your views here.


def profile(request, pk):
    profiles = Profile.objects.get(username=pk)
    posts = Post.objects.filter(created_by = request.user)
    return render(request, 'userprofile/profile.html', {'profiles': profiles, 'posts': posts})

def edit_profile(request, pk):
    edit = Profile.objects.get(username = pk)
    if request.method == 'POST':
        edit.first_name = request.POST.get('first_name')
        edit.last_name = request.POST.get('last_name')
        edit.role = request.POST.get('role')
        edit.location = request.POST.get('location')
        edit.dob = request.POST.get('dob')
        edit.mobile = request.POST.get('mobile_number')
        if request.FILES.get('profile_image'):
            edit.profile_image = request.FILES['profile_image']
        edit.save()
        messages.success(request, 'Your profile has been successfully updated.')
        return redirect('profile', pk=pk)
    return render(request, 'userprofile/edit_profile.html', {'edit': edit})
