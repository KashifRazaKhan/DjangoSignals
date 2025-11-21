from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver, Signal
from django.contrib.auth.models import User
from .models import Profile

profile_created_signal = Signal()


@receiver(pre_save, sender=User)
def generate_first_name(sender, instance, **kwargs):
    if not instance.first_name:
        instance.first_name = instance.username.capitalize()

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
        print(f'The profile of the newly registered user "{instance.username}" has been created.')

@receiver(post_save, sender=Profile)
def trigger_profile_created_signal(sender, instance, created, **kwargs):
    if created:
        profile_created_signal.send(sender=Profile, profile=instance)


@receiver(profile_created_signal)
def send_welcome_email(sender, profile, **kwargs):
    print(f"Welcome email sent to {profile.user.email}")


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


