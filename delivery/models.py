from django.db import models
from orders.models import Order
from partners.models import PartnerProfile
from users.models import User


class Delivery(models.Model):

    STATUS_CHOICES = [
        ('assigned', 'Assigned'),
        ('prepared', 'Prepared by Partner'),
        ('picked_up', 'Picked up by Rider'),
        ('delivered', 'Delivered to Member'),
        ('failed', 'Delivery Failed'),
    ]

    FROZEN_SOURCE_CHOICES = [
        ('system', 'System'),
        ('partner', 'Partner Override'),
    ]

    order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE
    )

    partner = models.ForeignKey(
        PartnerProfile,
        on_delete=models.CASCADE
    )

    rider = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={'role': 'rider'}
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='assigned'
    )

    is_frozen = models.BooleanField(default=False)

    frozen_decision_source = models.CharField(
        max_length=20,
        choices=FROZEN_SOURCE_CHOICES,
        default='system'
    )

    assigned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Delivery for Order #{self.order.id}"

    def update_status(self, new_status):
        allowed = {
            'assigned': ['prepared'],
            'prepared': ['picked_up'],
            'picked_up': ['delivered'],
        }

        if new_status in allowed.get(self.status, []):
            self.status = new_status
            self.save()

    def partner_override_frozen(self, is_frozen):
        self.is_frozen = is_frozen
        self.frozen_decision_source = 'partner'
        self.save()
