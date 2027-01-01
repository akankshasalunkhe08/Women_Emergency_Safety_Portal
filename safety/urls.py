
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='safety/login.html'
        ),
        name='login'
    ),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('add-contact/', views.add_contact, name='add_contact'),

    path('view-contacts/', views.view_contacts, name='view_contacts'),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
]
