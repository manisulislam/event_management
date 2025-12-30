from django.db import models

class EventCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Event(models.Model):
    organizer = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'organizer'}
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(EventCategory, on_delete=models.SET_NULL, null=True)
    location = models.CharField(max_length=255)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    banner = models.ImageField(upload_to='event_banners/', null=True, blank=True)
    capacity = models.PositiveIntegerField()
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title
