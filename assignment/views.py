from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Assignment
from .forms import AssignmentForm


# --- List Assignments ---
def assignment_lists(request):
    """Display full list of assignments for the logged-in user."""
    if not request.user.is_authenticated:
        return redirect("login_page")

    assignments = Assignment.objects.filter(
        created_by=request.user
    ).order_by("deadline")

    return render(request, "Assignment/assignment_lists.html", {
        "assignments": assignments
    })


# --- Add Assignment ---
def add_assignment(request):
    """Create a new assignment."""
    if not request.user.is_authenticated:
        return redirect("login_page")

    if request.method == "POST":
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.created_by = request.user
            assignment.save()
            messages.success(request, "Assignment added successfully.")
            return redirect("assignments_list")
    else:
        form = AssignmentForm()

    return render(request, "Assignment/assignment_form.html", {
        "form": form,
        "action": "Add"
    })


# --- Edit Assignment ---
def edit_assignment(request, pk):
    """Edit an existing assignment (only if created by the user)."""
    if not request.user.is_authenticated:
        return redirect("login_page")

    assignment = get_object_or_404(Assignment, pk=pk, created_by=request.user)

    if request.method == "POST":
        form = AssignmentForm(request.POST, instance=assignment)
        if form.is_valid():
            form.save()
            messages.success(request, "Assignment updated successfully.")
            return redirect("assignments_list")
    else:
        form = AssignmentForm(instance=assignment)

    return render(request, "Assignment/assignment_form.html", {
        "form": form,
        "action": "Edit"
    })


# --- Delete Assignment ---
def delete_assignment(request, pk):
    """Delete an assignment (confirmation required)."""
    if not request.user.is_authenticated:
        return redirect("login_page")

    assignment = get_object_or_404(Assignment, pk=pk, created_by=request.user)

    if request.method == "POST":
        assignment.delete()
        messages.success(request, "Assignment deleted successfully.")
        return redirect("assignments_list")

    # Show confirmation page on GET
    return render(request, "Assignment/assignment_confirm_delete.html", {
        "assignment": assignment
    })


# --- Calendar View ---
def calendar_view(request):
    """Show assignments grouped by date (basic calendar view)."""
    if not request.user.is_authenticated:
        return redirect("login_page")

    assignments = Assignment.objects.filter(
        created_by=request.user
    ).order_by("deadline")

    events = [
        {
            "id": a.pk,
            "title": a.title,
            "deadline": a.deadline.isoformat(),
            "status": a.status,
        }
        for a in assignments
    ]

    return render(request, "Assignment/calendar.html", {"events": events})
