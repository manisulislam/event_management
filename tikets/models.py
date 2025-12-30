from django.db import models
from events.models import Event


class Ticket(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()
    sales_start = models.DateTimeField()
    sales_end = models.DateTimeField()

    def __str__(self):
        return f"{self.name} - {self.event.title}"
