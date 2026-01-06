from django.db.models.signals import post_save
from django.dispatch import receiver

from orders.models import Order
from delivery.models import Delivery
from partners.models import PartnerMealPlan

@receiver(post_save, sender=Order)
def create_delivery_for_order(sender, instance, created, **kwargs):
    if not created:
        return

    # Find partner from weekly plan
    partner_plan = PartnerMealPlan.objects.filter(
        menu=instance.menu
    ).first()

    if not partner_plan:
        return  # No partner assigned yet

    Delivery.objects.create(
        order=instance,
        partner=partner_plan.partner
    )
