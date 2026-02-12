from django.contrib import admin
from django.utils import timezone

from real_estate_app.models import Agent, Property, Characteristic


# Register your models here.
class AgentAdmin(admin.ModelAdmin):
    list_display = ('name', 'surname')

    def has_add_permission(self, request):
        return request.user.is_superuser

class CharacteristicAdmin(admin.ModelAdmin):
    list_display = ('name', )

    def has_add_permission(self, request):
        return request.user.is_superuser

class PropertyAdmin(admin.ModelAdmin):
    list_display = ('name', 'area', 'location')

    def get_queryset(self, request):
        qs = super(PropertyAdmin, self).get_queryset(request)
        if request.user.is_superuser:
            return qs.filter(date_added = timezone.now().date()).all()

    def has_add_permission(self, request):
        return Agent.objects.filter(user=request.user).exists()

    def has_delete_permission(self, request, obj=None):
        return obj is not None and obj.characteristics.all().count() == 0

    def has_change_permission(self, request, obj=None):
        return obj is not None and obj.agents.filter(user=request.user).exists()

    def save_model(self, request, obj, form, change):
        if not change:
            obj.save()
            agent = Agent.objects.filter(user=request.user).first()
            obj.agents.add(agent)

        super().save_model(request, obj, form, change)

admin.site.register(Agent, AgentAdmin)
admin.site.register(Property, PropertyAdmin)
admin.site.register(Characteristic, CharacteristicAdmin)