from django.db import models

class Fitness(models.Model):

    name = models.CharField(max_length=100)

    steps = models.IntegerField()

    workout_minutes = models.IntegerField()

    calories_burned = models.IntegerField()

    goal = models.IntegerField()

    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name