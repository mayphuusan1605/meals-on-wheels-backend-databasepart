from django.db import models
from partners.models import PartnerProfile
from meals.models import Meal
from delivery.models import Delivery
from users.models import User


class FoodSafetyChecklist(models.Model):
    partner = models.ForeignKey(PartnerProfile, on_delete=models.CASCADE)
    check_date = models.DateField()
    hygiene_ok = models.BooleanField()
    equipment_clean = models.BooleanField()
    storage_ok = models.BooleanField()
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Safety Check - {self.partner} ({self.check_date})"


class MealTemperatureLog(models.Model):
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)
    partner = models.ForeignKey(PartnerProfile, on_delete=models.CASCADE)
    delivery = models.ForeignKey(Delivery, on_delete=models.SET_NULL, null=True, blank=True)
    temperature_celsius = models.FloatField()
    is_frozen = models.BooleanField()
    recorded_at = models.DateTimeField(auto_now_add=True)


class DeliverySafetyCheck(models.Model):
    delivery = models.OneToOneField(Delivery, on_delete=models.CASCADE)
    rider = models.ForeignKey(User, on_delete=models.CASCADE)
    packaging_intact = models.BooleanField()
    temperature_ok = models.BooleanField()
    delivery_notes = models.TextField(blank=True)
    checked_at = models.DateTimeField(auto_now_add=True)
