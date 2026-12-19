from django.contrib import admin
from .models import User, Role


class RoleNameFilter(admin.SimpleListFilter):
    title = "Role Filter"
    parameter_name = "role_name"

    def lookups(self, request, model_admin):
        roles = (
            model_admin.model.objects
            .values_list('role_name', flat=True)
            .distinct()
        )

        return [
            (role, role)
            for role in roles
        ]

    def queryset(self, request, queryset):
        if self.value():
            return queryset.filter(
                role_name=self.value()
            )

        return queryset

class RoleAdmin(admin.ModelAdmin):
    list_display = ['role_id', 'role_name']
    list_filter = [RoleNameFilter]
    readonly_fields = ['serial_number']


class UserAdmin(admin.ModelAdmin):
    # fields = ['user_id', 'role_id', 'role_name', 'user_name', 'email', 'phone', 'password', 'created_at', 'updated_at']
    list_display = ['user_id', 'role_id', 'role_name', 'user_name', 'email', 'phone', 'password', 'created_at', 'updated_at']
    readonly_fields = ['password', 'serial_number']
    list_filter = ['user_id', 'phone']
    search_fields = ['email']

    # form = UserModelManager

admin.site.register(User, UserAdmin)
admin.site.register(Role, RoleAdmin)
