from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile

@receiver(pre_save, sender=User)
def generate_first_name(sender, instance, **kwargs):
    if not instance.first_name:
        instance.first_name = instance.username.capitalize()

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        print('The profile of the newly registered user has been created.')
