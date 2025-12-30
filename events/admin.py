from django.contrib import admin
from .models import Event, EventCategory

@admin.register(EventCategory)
class EventCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'organizer', 'category', 'start_date', 'end_date', 'location', 'is_published')
    list_filter = ('category', 'is_published', 'start_date')
    search_fields = ('title', 'description', 'location', 'organizer__username')
    date_hierarchy = 'start_date'
    ordering = ('-start_date',)
