from django.db.models.signals import pre_save
from django.dispatch import receiver

from real_estate_app.models import Property


@receiver(pre_save, sender=Property)
def handle_save(sender, instance, **kwargs):
    old_instance = Property.objects.filter(id=instance.id).first()
    if old_instance and old_instance.sold == False and instance.sold == True:
        agents = instance.agents.all()
        for agent in agents:
            agent.sales += 1
            agent.save()