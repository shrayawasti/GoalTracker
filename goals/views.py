from django.contrib.auth.decorators import login_required
from django.forms import ModelForm
from django.shortcuts import redirect, render

from .models import Goal


class GoalForm(ModelForm):
    class Meta:
        model = Goal
        fields = ["title"]


@login_required
def workspace(request):
    form = GoalForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        goal = form.save(commit=False)
        goal.owner = request.user
        goal.save()
        return redirect("workspace")

    goals = Goal.objects.filter(owner=request.user).order_by("-created_at", "-pk")
    return render(request, "goals/workspace.html", {"form": form, "goals": goals})
