"""Define the topics and journal entries stored by Learning Log."""
from django.db import models


class Topic(models.Model):
    """A subject the user is learning about."""

    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return the topic title for display."""
        return self.text


class Entry(models.Model):
    """A dated note that belongs to a topic."""

    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "entries"

    def __str__(self):
        """Return a short preview for the admin list."""
        return self.text[:50] + ("…" if len(self.text) > 50 else "")
