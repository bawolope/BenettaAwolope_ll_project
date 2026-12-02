"""Make topics and entries editable through Django's admin site."""
from django.contrib import admin

from .models import Entry, Topic

# Register both models so entries can be assigned to a topic.
admin.site.register(Topic)
admin.site.register(Entry)
