from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Goal


class WorkspaceTests(TestCase):
    def test_sign_in_required(self):
        response = self.client.get(reverse("workspace"))
        self.assertRedirects(response, "/accounts/login/?next=/")

    def test_goal_belongs_to_signed_in_user(self):
        users = get_user_model().objects
        owner = users.create_user(username="owner")
        other = users.create_user(username="other")
        self.client.force_login(owner)
        response = self.client.post(reverse("workspace"), {
            "title": "Practice interviews", "owner": other.pk,
        }, follow=True)
        self.assertContains(response, "Practice interviews")
        self.assertEqual(Goal.objects.get().owner, owner)
        self.client.force_login(other)
        self.assertNotContains(self.client.get(reverse("workspace")), "Practice interviews")
