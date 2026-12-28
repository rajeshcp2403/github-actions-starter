import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods

from .models import Task


@ensure_csrf_cookie
def index(request):
    return render(request, "tasks/index.html")


@require_http_methods(["GET", "POST"])
def task_list(request):
    if request.method == "GET":
        tasks = [task.as_dict() for task in Task.objects.order_by("id")]
        return JsonResponse({"tasks": tasks})

    try:
        title = str(json.loads(request.body)["title"]).strip()
    except (ValueError, KeyError, TypeError):
        title = ""
    if not title or len(title) > 200:
        return JsonResponse({"error": "Enter a title of 1 to 200 characters."}, status=400)
    return JsonResponse(Task.objects.create(title=title).as_dict(), status=201)


@require_http_methods(["PATCH", "DELETE"])
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "DELETE":
        task.delete()
        return HttpResponse(status=204)
    task.done = not task.done
    task.save()
    return JsonResponse(task.as_dict())
