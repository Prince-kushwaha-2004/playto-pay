import os
import sys

# ── Path fix ─────────────────────────────────────────────────────────────────
# /app/celery.py (the spec-required stub at the backend root) shadows the real
# 'celery' pip package when Python's sys.path includes /app.
# We temporarily remove /app so that 'from celery import Celery' below resolves
# to the installed package, then restore it immediately after.
_app_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
_path_was_present = _app_root in sys.path
if _path_was_present:
    sys.path.remove(_app_root)

from celery import Celery  # noqa: E402

if _path_was_present:
    sys.path.insert(0, _app_root)
# ─────────────────────────────────────────────────────────────────────────────

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.core.settings")

app = Celery("playto_payout")

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
app.config_from_object("django.conf:settings", namespace="CELERY")

# Load task modules from all registered Django apps.
app.autodiscover_tasks()


@app.task(bind=True, ignore_result=True)
def debug_task(self):
    print(f"Request: {self.request!r}")
