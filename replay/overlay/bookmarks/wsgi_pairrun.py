"""The app's own wsgi.py, with tracing started first."""

from bookmarks.tracing import start_tracing

start_tracing()
from bookmarks.wsgi import application  # noqa: E402, F401
