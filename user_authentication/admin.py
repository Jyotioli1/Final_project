from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DefaultUserAdmin
from.models import CustomUser

# Register your models here.
class customUserAdmin(DefaultUserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password') }), #loggin details
        ('Personal info', {'fields' :('first_name', 'last_name', 'email')}), #Personal info
        ('roles', {'fields':('is_client', 'is_stock', 'is_admin')}), #roles fields
        ('Permission', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups','user_permissions')}), #add permissions
    )

    # Customize fields in the users creation form(wen creating a new user)
add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2', 'is_authenticated', 'is_client', 'is_stock', 'is_admin')
        }),
    )

    #Customize what fields are display in the admin panel
list_display = ('username', 'email', 'first_name', 'last_name', 'is_client', 'is_stock', 'is_admin', 'is_staff', 'is_superuser',
    'is_authenticated')
    
    #Filter user based on their roles and authentication status
list_filter = ('is_client', 'is_stock', 'is_admin', 'is_authenticated', 'is_staff', 'is_superuser')

    #Customize queryset to separate and staff in the admin panel list view
def get_queryset(self, request):
    queryset = super().get_queryset(request)
    if request.user.is_superuser:
        return queryset # to see all users if the user is a superuser
    return queryset.filter(is_superuser=False) # Non-superuser users will not see superusers in the list view
    
    # Register the custom user model with the custom admin class
admin.site.register(CustomUser, customUserAdmin)