from django.contrib import admin
from django.urls import path
from tracker.views import index, delete_entry

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index),
    path('delete/<str:entry_id>/', delete_entry),
]