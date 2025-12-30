from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Event, EventCategory
from .forms import EventForm 

# List all published events
def event_list(request):
    events = Event.objects.filter(is_published=True).order_by('start_date')
    categories = EventCategory.objects.all()
    return render(request, 'events/event_list.html', {'events': events, 'categories': categories})

# Event details page
def event_detail(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    return render(request, 'events/event_detail.html', {'event': event})

# Create a new event (organizer only)
@login_required
def event_create(request):
    if request.user.role != 'organizer':
        return redirect('events:event_list')

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.organizer = request.user
            event.save()
            return redirect('events:event_detail', event.id)
    else:
        form = EventForm()
    return render(request, 'events/event_form.html', {'form': form, 'title': 'Create Event'})

# Edit an existing event (organizer only)
@login_required
def event_edit(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.user != event.organizer:
        return redirect('events:event_detail', event_id)

    if request.method == 'POST':
        form = EventForm(request.POST, request.FILES, instance=event)
        if form.is_valid():
            form.save()
            return redirect('events:event_detail', event.id)
    else:
        form = EventForm(instance=event)
    return render(request, 'events/event_form.html', {'form': form, 'title': 'Edit Event'})

# Delete an event (organizer only)
@login_required
def event_delete(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.user == event.organizer:
        event.delete()
    return redirect('events:event_list')

# List events by category
def events_by_category(request, category_id):
    category = get_object_or_404(EventCategory, id=category_id)
    events = Event.objects.filter(category=category, is_published=True)
    return render(request, 'events/event_list.html', {'events': events, 'category': category})
