from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.home, name='home'),  # Home page
    path('add/', views.add_post, name='add_post'),  # Add new post
    path('edit/<int:post_id>/', views.edit_post, name='edit_post'),  # Edit post by ID
    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),  # Delete post by ID
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),  # View post detail
    path('user/<str:username>/', views.user_profile, name='user_profile'),  # User profile page
    path('logout/', views.logout_view, name='logout'),  # Custom logout view
    path('profile/edit/', views.profile_edit, name='profile_edit'),  # Edit logged-in user's profile
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('register/', views.register, name='register'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('password-change/', auth_views.PasswordChangeView.as_view(
        template_name='registration/password_change.html',
        success_url='/password-change-done/'
    ), name='password_change'),

    path('password-change-done/', auth_views.PasswordChangeDoneView.as_view(
        template_name='registration/password_change_done.html'
    ), name='password_change_done'),

]
