from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.contrib.auth.models import User

@receiver(pre_save, sender=User)
def generate_first_name(sender, instance, **kwargs):
    if not instance.first_name:
        instance.first_name = instance.username.capitalize()
