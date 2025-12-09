from django.urls import path
from . import views


urlpatterns = [
    # Assignments CRUD
    path('assignments/', views.assignment_lists, name='assignments_list'),
    path('assignments/add/', views.add_assignment, name='add_assignment'),
    path('assignments/<int:pk>/edit/', views.edit_assignment, name='edit_assignment'),
    path('assignments/<int:pk>/delete/', views.delete_assignment, name='delete_assignment'),
    path('calendar/', views.calendar_view, name='calendar'),
]
