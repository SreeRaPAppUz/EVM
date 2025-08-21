from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from django.utils.crypto import get_random_string
from .models import Event

def generate_receipt_number():
    return f"REC-{get_random_string(6).upper()}"

def add_event(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        event_type = request.POST.get('event_type')
        date = request.POST.get('date')
        time = request.POST.get('time')
        location = request.POST.get('location')
        phone_number = request.POST.get('phone_number')
        equipment = request.POST.get('equipment')
        
        receipt_number = generate_receipt_number()
        
        Event.objects.create(
            name=name,
            event_type=event_type,
            date=date,
            time=time,
            location=location,
            phone_number=phone_number,
            equipment=equipment,
            customer=request.user,
            receipt_number=receipt_number,
        )
        
        messages.success(request, f"Event booked successfully! Your receipt number is {receipt_number}.")
        return redirect('manage_events')
    
    return render(request, 'add_event.html')


@login_required
def manage_events(request):
    events = Event.objects.filter(customer=request.user)
    return render(request, 'manage_events.html', {'events': events})

@login_required
def edit_event(request, event_id):
    # Retrieve the event to edit
    event = get_object_or_404(Event, id=event_id)

    if request.method == 'POST':
        # Update event details with the data from the form
        event.name = request.POST.get('name')
        event.event_type = request.POST.get('event_type')
        event.date = request.POST.get('date')
        event.time = request.POST.get('time')
        event.location = request.POST.get('location')
        event.phone_number = request.POST.get('phone_number')
        event.equipment = request.POST.get('equipment')

        # Save the updated event to the database
        event.save()

        # Redirect to the page where the updated event can be viewed (or back to event management)
        return redirect('manage_events')  # You can also redirect to a specific event detail page

    # If it's a GET request, render the edit event form with the current event data
    return render(request, 'edit_event.html', {'event': event})

def cancel_event(request, event_id):
    # Get the event by ID
    event = get_object_or_404(Event, id=event_id)

    if event.status != 'Cancelled':  # Check if the event isn't already canceled
        event.status = 'Cancelled'  # Update the status to 'Cancelled'
        event.save()

    # Redirect back to the manage events page after cancellation
    return redirect('manage_events')

def ContactUs(request):
    return render(request,"contactus.html")

@login_required
def profile_view(request):
    user = request.user  # Get the logged-in user

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')

        if username and email:
            user.username = username
            user.email = email
            user.save()
            messages.success(request, "Profile updated successfully!")

        if old_password and new_password:
            if check_password(old_password, user.password):
                user.set_password(new_password)
                user.save()
                update_session_auth_hash(request, user)
                messages.success(request, "Password updated successfully!")
            else:
                messages.error(request, "Old password is incorrect.")

        return redirect('profile')

    return render(request, 'profile.html', {'user': user})