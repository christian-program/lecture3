from django import forms


class NewTaskForm(forms.Form):
    task = forms.CharField(label="add a new task ", max_length="50")