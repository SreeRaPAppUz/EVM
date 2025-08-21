from django.contrib import messages
from django.shortcuts import get_object_or_404, render,redirect
from EVM.models import ContactUs
from users.models import Event
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
# Create your views here.


def report_view(request):
    contact_messages = ContactUs.objects.all()
    return render(request, 'report.html', {'contact_messages': contact_messages})



def manage_users(request):
    if not request.user.is_superuser:
        return redirect('index') 

    users = User.objects.all()
    return render(request, 'manage_users.html', {'users': users})


def add_user(request):
    if not request.user.is_superuser:  # Restrict to superusers
        messages.error(request, "You are not authorized to access this page.")
        return redirect('manage_users')

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please choose a different username.")
            return redirect('add_user')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists. Please choose a different email.")
            return redirect('add_user')


        # Create the new user
        User.objects.create(
            username=username,
            email=email,
            password=make_password(password),
        )
        messages.success(request, "User added successfully!")
        return redirect('manage_users')

    return render(request, 'add_user.html')

def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        if request.POST.get('password'): 
            user.set_password(request.POST.get('password'))
        user.save()
        return redirect('manage_users')
    return render(request, 'edit_user.html', {'user': user})

def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('manage_users')

@login_required
def admin_booked_events(request):
    events = Event.objects.all().order_by('-created_at')
    return render(request, 'admin_booked_events.html', {'events': events})

def update_event_status(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        
        if new_status in dict(Event.STATUS_CHOICES):
            event.status = new_status
            event.save()
            messages.success(request, f"Event status updated to {new_status} successfully!")
        else:
            messages.error(request, "Invalid status selected.")
    
    return redirect('Booked_Events')