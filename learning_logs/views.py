"""Render the home page, the topic list, and individual topics."""
from django.shortcuts import get_object_or_404, render

from .models import Topic


def index(request):
    """Display the Learning Log home page."""
    return render(request, "learning_logs/index.html")


def topics(request):
    """List topics in the order they were created."""
    topics = Topic.objects.order_by("date_added", "pk")
    return render(request, "learning_logs/topics.html", {"topics": topics})


def topic(request, topic_id):
    """Display one topic and its entries, with the newest entries first."""
    topic = get_object_or_404(Topic, pk=topic_id)
    entries = topic.entry_set.order_by("-date_added", "-pk")
    return render(
        request, "learning_logs/topic.html", {"topic": topic, "entries": entries}
    )
