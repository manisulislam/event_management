from django.urls import path
from . import views

app_name='events'

urlpatterns = [
    path('event_list/', views.event_list, name='event_list'),
    path('<int:event_id>/', views.event_detail, name='event_detail'),
    path('create/', views.event_create, name='event_create'),
    path('<int:event_id>/edit/', views.event_edit, name='event_edit'),
    path('<int:event_id>/delete/', views.event_delete, name='event_delete'),
    path('category/<int:category_id>/', views.events_by_category, name='events_by_category'),
]

