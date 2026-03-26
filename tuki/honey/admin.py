from django.contrib import admin

from honey.models import Group, Honey, Stock, Order, Feedback

# Register your models here.
@admin.register(Honey)
class HoneyAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'group__id']


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ["id", "name",]


@admin.register(Stock)
class GroupAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "count",]


@admin.register(Order)
class GroupAdmin(admin.ModelAdmin):
    list_display = ["id", "name",]


@admin.register(Feedback)
class GroupAdmin(admin.ModelAdmin):
    list_display = ["id", "name",]