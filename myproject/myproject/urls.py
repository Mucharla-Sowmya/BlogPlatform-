from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from myapp import views  # your app views (like home)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('myapp.urls')),

    # Auth routes
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Main app views
    path('', views.home, name='home'),  # Home page
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('add/', views.add_post, name='add_post'),
    path('post/<int:post_id>/delete/', views.delete_post, name='delete_post'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),

    # Include myapp.urls (for additional routes like user profile etc.)
    path('', include('myapp.urls')),  # Optional if needed
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
