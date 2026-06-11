from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

from .models import LeaveRequest
from .forms import RegisterForm, LeaveRequestForm
from django.http import JsonResponse



# REGISTER
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


# LOGIN
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


# DASHBOARD
@login_required
def dashboard(request):
    leaves = LeaveRequest.objects.filter(employee=request.user)

    print("Current user:", request.user.username)
    print("Total leaves:", leaves.count())

    for leave in leaves:
        print(
            leave.id,
            leave.employee.username,
            leave.status
        )

    total = leaves.count()
    pending = leaves.filter(status="PENDING").count()

    return render(request, "dashboard.html", {
        "total": total,
        "pending": pending
    })

# APPLY LEAVE
@login_required
def apply_leave(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)

        if form.is_valid():
            leave = form.save(commit=False)
            leave.employee = request.user
            leave.save()
            return redirect('my_leaves')
    else:
        form = LeaveRequestForm()

    return render(request, 'apply_leave.html', {'form': form})
@login_required
def apply_leave(request):
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)

        if form.is_valid():
            leave = form.save(commit=False)
            leave.employee = request.user

            # if "Other" is selected, use custom reason
            if leave.reason_choice != 'OTHER':
                leave.custom_reason = leave.get_reason_choice_display()

            leave.save()
            return redirect('my_leaves')

    else:
        form = LeaveRequestForm()

    return render(request, 'apply_leave.html', {'form': form})


# MY LEAVES
@login_required
def my_leaves(request):
    leaves = LeaveRequest.objects.filter(employee=request.user)
    return render(request, 'my_leaves.html', {'leaves': leaves})
@login_required
def my_leaves(request):
    print("Logged in user:", request.user.username)

    leaves = LeaveRequest.objects.filter(employee=request.user)

    print("Leaves found:", leaves.count())

    return render(request, 'my_leaves.html', {'leaves': leaves})



# HR DASHBOARD
@login_required
def hr_dashboard(request):
    leaves = LeaveRequest.objects.all().order_by('-created_at')
    return render(request, 'hr_dashboard.html', {'leaves': leaves})
@login_required
def dashboard(request):
    total = LeaveRequest.objects.count()
    pending = LeaveRequest.objects.filter(status="PENDING").count()

    return render(request, "dashboard.html", {
        "total": total,
        "pending": pending
    })


# APPROVE
@login_required
def approve_leave(request, leave_id):
    leave = LeaveRequest.objects.get(id=leave_id)
    leave.status = 'APPROVED'
    leave.save()
    return redirect('hr_dashboard')


# REJECT
@login_required
def reject_leave(request, leave_id):
    leave = LeaveRequest.objects.get(id=leave_id)
    leave.status = 'REJECTED'
    leave.save()
    return redirect('hr_dashboard')
@login_required
def leave_calendar(request):
    leaves = LeaveRequest.objects.filter(status="APPROVED")
    return render(request, 'calendar.html', {'leaves': leaves})
def leave_calendar(request):
    leaves = LeaveRequest.objects.filter(status="APPROVED")

    events = []

    for leave in leaves:
        events.append({
            "title": leave.employee.username,
            "start": str(leave.start_date),
            "end": str(leave.end_date),
            "color": "green"
        })

    return render(request, "calendar.html", {"events": events})
def leave_calendar(request):
    return render(request, "calendar.html")

def calendar_events(request):
    leaves = LeaveRequest.objects.filter(status="APPROVED")

    events = []
    for leave in leaves:
        events.append({
            "title": leave.employee.username,
            "start": str(leave.start_date),
            "end": str(leave.end_date),
        })

    return JsonResponse(events, safe=False)



