from django.test import TestCase

from .models import Task


class TaskTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertContains(response, "To-do list")

    def test_add_task(self):
        response = self.client.post(
            "/api/tasks/", {"title": "Learn Actions"}, content_type="application/json"
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Task.objects.count(), 1)

    def test_empty_title_rejected(self):
        response = self.client.post(
            "/api/tasks/", {"title": "  "}, content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)

    def test_toggle_and_delete(self):
        task = Task.objects.create(title="Test")
        url = f"/api/tasks/{task.id}/"
        self.assertTrue(self.client.patch(url).json()["done"])
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(Task.objects.exists())
