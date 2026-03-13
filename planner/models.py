from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    """Custom user model for the study planner."""

    # You can add custom fields here later if needed
    pass


class StudyGoal(models.Model):
    """A long- or short-term study goal for a user."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="study_goals")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    target_hours = models.DecimalField(max_digits=5, decimal_places=2, help_text="Total hours you aim to study for this goal.")
    deadline = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_completed = models.BooleanField(default=False)

    class Meta:
        ordering = ["deadline", "-created_at"]

    def __str__(self) -> str:
        return f"{self.title} ({self.user.username})"


class StudySession(models.Model):
    """An individual study session that can be linked to a goal."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="study_sessions")
    goal = models.ForeignKey(
        StudyGoal,
        on_delete=models.SET_NULL,
        related_name="sessions",
        null=True,
        blank=True,
    )
    started_at = models.DateTimeField(default=timezone.now)
    ended_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-started_at"]

    def __str__(self) -> str:
        label = self.goal.title if self.goal else "Unassigned"
        return f"Session for {label} by {self.user.username} at {self.started_at:%Y-%m-%d %H:%M}"

    @property
    def duration_minutes(self) -> float | None:
        """Return the session duration in minutes if it has an end time."""
        if not self.ended_at:
            return None
        delta = self.ended_at - self.started_at
        return round(delta.total_seconds() / 60.0, 2)

