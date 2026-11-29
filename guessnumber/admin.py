from django.contrib import admin
from django.contrib.auth.models import Group

from .models import Game, Try


class TryInline(admin.TabularInline):
    model = Try
    extra = 0
    readonly_fields = ("created_at",)


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ("user", "number", "tries_count", "is_finished", "created_at")
    list_filter = ("user",)
    search_fields = ("user__username", "number")
    inlines = [TryInline]
    date_hierarchy = "created_at"

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("tries")


admin.site.unregister(Group)