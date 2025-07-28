from django.apps import AppConfig

class MyappConfig(AppConfig):  # Replace with your actual app name
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'myapp'  # Update with your app's folder name

    def ready(self):
        import myapp.signals  # Connect signals on app load
