from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

# ------------------------
# Product Model
# ------------------------
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField(blank=True, null=True)  # <-- ensure column exists
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    def __str__(self):
        return self.name


# ------------------------
# Order Model
# ------------------------
class Product(models.Model):
    dish = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField(blank=True, null=True)  # optional
    image = models.ImageField(upload_to='products/', blank=True, null=True)

    def __str__(self):
        return self.dish

class Order(models.Model):
    dish = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.TextField()
    payment_mode = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.dish.dish}"

# ------------------------
# Profile Model
# ------------------------
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=150)
    father_name = models.CharField(max_length=150)
    mother_name = models.CharField(max_length=150)
    date_of_birth = models.DateField()
    address = models.TextField()
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.full_name


# ------------------------
# Signal to auto-create Profile
# ------------------------
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
