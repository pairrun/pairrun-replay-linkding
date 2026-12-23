# Bookmarks to show in pairrun's runs: 60, with three of 40 tags each. The same every time.
from datetime import datetime, timedelta, timezone

from django.contrib.auth.models import User

from bookmarks.models import Bookmark, Tag

owner = User.objects.get(username="admin")
start = datetime(2026, 1, 1, tzinfo=timezone.utc)
tags = [Tag.objects.create(name=f"tag{i:02}", date_added=start, owner=owner) for i in range(1, 41)]
for i in range(1, 61):
    bookmark = Bookmark.objects.create(
        url=f"https://example.com/{i}", title=f"Pairrun bookmark {i:02}", description="Made for pairrun",
        date_added=start + timedelta(minutes=i), date_modified=start + timedelta(minutes=i), owner=owner,
    )
    bookmark.tags.set([tags[(i + n) % 40] for n in (0, 7, 13)])
