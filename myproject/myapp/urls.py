from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Home & posts
    path('', views.home, name='home'),                          # Home page
    path('add/', views.add_post, name='add_post'),              # Add new post
    path('edit/<int:post_id>/', views.edit_post, name='edit_post'),  # Edit post
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),  # Delete post
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),    # Post detail
    path('user/<str:username>/', views.user_profile, name='user_profile'), # Public profile

    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),          # Custom logout view
    path('register/', views.register, name='register'),

    # Profile update
    path('profile/edit/', views.profile_edit, name='profile_edit'),
]
