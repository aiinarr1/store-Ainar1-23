from django.contrib import admin
from users_app.models import User
from storeProducts.admin import BasketAdmin

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username',)
    inlines = [BasketAdmin]