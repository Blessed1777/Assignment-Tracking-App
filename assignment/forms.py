from django import forms
from .models import Assignment




class AssignmentForm(forms.ModelForm):
    """ModelForm for Assignment. Uses HTML5 datetime-local input for convenience."""
    deadline = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        input_formats=['%Y-%m-%dT%H:%M']
    )


    class Meta:
        model = Assignment
        fields = ['title', 'description', 'course', 'deadline', 'status']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'status': forms.Select(),
        }
