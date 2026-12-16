from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LogoutView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from .views.search import search
from . import views

urlpatterns = [
    path('', views.home, name='home'),
     path('search/', search, name='search'),
    path('contacts/', views.contacts, name='contacts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path(
        'profile/password/',
        views.PasswordChangeView.as_view(),
        name='password_change'
    ),
    path('about_site/', views.about_site, name='about_site'),
    path('about_owner/', views.about_owner, name='about_owner'),
    path('privacy/', views.privacy, name='privacy'),
    
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            template_name='password/reset.html',
            email_template_name='password/reset_email.html',
            subject_template_name='password/reset_subject.txt'
        ),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='password/reset_done.html'
        ),
        name='password_reset_done'
    ),
    path(
        'password-reset/confirm/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='password/reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),
    path(
        'password-reset/complete/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='password/reset_complete.html'
        ),
        name='password_reset_complete'
    ),

   
]