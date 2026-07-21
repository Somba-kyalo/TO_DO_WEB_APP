from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "completed",
        "due_date",
        "created_at",
        "updated_at",
    )

    list_filter = (
        "completed",
        "due_date",
        "created_at",
    )

    search_fields = (
        "title",
        "description",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 10

    readonly_fields = (
        "created_at",
        "updated_at",
    )