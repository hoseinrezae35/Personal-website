from django.contrib import admin

from .models import *


@admin.register(Profile)
class ProfileModelAdmin(admin.ModelAdmin):
    list_display = ("id", "fullname", "email", "created_date")


@admin.register(Services)
class ServicesModelAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_date")


@admin.register(Portfolio)
class PortfolioModelAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_date")


@admin.register(TagFieldModel)
class TagFieldModelAdmin(admin.ModelAdmin):
    list_display = ("id", "title")

@admin.register(JobModel)
class JobModelAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "title")


@admin.register(Comments)
class CommentModelAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "job", "type")


@admin.register(BlogModel)
class BlogModelAdmin(admin.ModelAdmin):
    list_display = ("id", "author", "title")


@admin.register(ContactModel)
class ContactModelAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "subject", "email", "created_date")