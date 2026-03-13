from django.contrib import admin

from .models import User, StudyGoal, StudySession


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "is_staff", "is_active")
    search_fields = ("username", "email")


@admin.register(StudyGoal)
class StudyGoalAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "target_hours", "deadline", "is_completed")
    list_filter = ("is_completed", "deadline")
    search_fields = ("title", "description", "user__username")


@admin.register(StudySession)
class StudySessionAdmin(admin.ModelAdmin):
    list_display = ("user", "goal", "started_at", "ended_at")
    list_filter = ("goal", "started_at")
    search_fields = ("notes", "user__username", "goal__title")

