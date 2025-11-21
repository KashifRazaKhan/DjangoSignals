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


@receiver(pre_save, sender=User)
def log_user_changes(sender, instance, **kwargs):
    if not instance.pk:
        return

    old_instance = User.objects.get(pk=instance.pk)

    changes = {}

    for field in ['first_name', 'last_name', 'email', 'username']:
        old = getattr(old_instance, field)
        new = getattr(instance, field)
        if old != new:
            changes[field] = {"old": old, "new": new}

    if changes:
        print("Changes detected:", changes)
