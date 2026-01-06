from django.db import models
from members.models import MemberProfile
from users.models import User
from meals.models import Meal


class Reassessment(models.Model):
    member = models.ForeignKey(MemberProfile, on_delete=models.CASCADE)
    assessment_date = models.DateField()
    assessed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    eligibility_status = models.CharField(max_length=50)
    notes = models.TextField(blank=True)
    next_review_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Reassessment - {self.member}"


class ReassessmentDietaryUpdate(models.Model):
    reassessment = models.ForeignKey(Reassessment, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.SET_NULL, null=True, blank=True)
    old_dietary_requirement = models.CharField(max_length=255)
    new_dietary_requirement = models.CharField(max_length=255)
    effective_from = models.DateField()


class ReassessmentRiskFactor(models.Model):
    reassessment = models.ForeignKey(Reassessment, on_delete=models.CASCADE)
    risk_type = models.CharField(max_length=100)
    severity_level = models.IntegerField()
    description = models.TextField()
