from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = "home"),
    path('detail/<slug:slug>', views.detail, name = "detail"),
    path('all-category', views.all_category, name = "all_category"),
    path('category-detail/<slug:slug>', views.category_detail, name = "category_detail"),
    path('create', views.create, name = "create"),
    path('update-post/<str:slug>', views.updatepost, name = "update_post"),
    path('delete/<str:slug>', views.delete, name = 'delete'),
]