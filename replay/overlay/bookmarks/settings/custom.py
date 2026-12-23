# The app's own place for changed settings. Here: the line of the view, for pairrun.
from .base import MIDDLEWARE as APP_MIDDLEWARE

MIDDLEWARE = [*APP_MIDDLEWARE, "bookmarks.tracing.ViewLineMiddleware"]
