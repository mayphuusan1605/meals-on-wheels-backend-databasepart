from django.db import models

class Meal(models.Model):
    name = models.CharField(max_length=100)
    is_vegetarian = models.BooleanField(default=False)
    is_diabetic_friendly = models.BooleanField(default=False)
    calories = models.PositiveIntegerField()

    def __str__(self):
        return self.name

class Menu(models.Model):
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Menu ({self.start_date} → {self.end_date})"

class MenuMeal(models.Model):
    menu = models.ForeignKey(Menu, on_delete=models.CASCADE)
    meal = models.ForeignKey(Meal, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('menu', 'meal')
