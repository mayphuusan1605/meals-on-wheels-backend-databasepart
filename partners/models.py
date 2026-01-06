from django.conf import settings
from django.db import models
from meals.models import Meal, Menu

User = settings.AUTH_USER_MODEL


class PartnerProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    kitchen_name = models.CharField(max_length=150)
    capacity_per_day = models.PositiveIntegerField()
    address = models.TextField()
    latitude = models.FloatField()
    longitude = models.FloatField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.kitchen_name


class PartnerMealPlan(models.Model):
    """
    Defines how many units of a specific meal
    a partner is responsible for preparing
    during a given weekly menu period.
    """

    partner = models.ForeignKey(
        PartnerProfile,
        on_delete=models.CASCADE
    )

    menu = models.ForeignKey(
        Menu,
        on_delete=models.CASCADE
    )

    meal = models.ForeignKey(
        Meal,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        help_text="Total quantity prepared by this partner for the menu week"
    )

    class Meta:
        unique_together = ('partner', 'menu', 'meal')
        verbose_name = "Partner Meal Plan"
        verbose_name_plural = "Partner Meal Plans"

    def __str__(self):
        return f"{self.partner} | {self.meal} | {self.quantity} (Week)"
