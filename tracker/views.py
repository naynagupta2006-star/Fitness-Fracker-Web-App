from django.shortcuts import render, redirect
from .models import Fitness


def home(request):

    feedback = ""
    goal_message = ""

    if request.method == "POST":

        name = request.POST.get('name')

        # empty value error fix
        steps = int(request.POST.get('steps') or 0)

        workout_hour = int(request.POST.get('workout_hour') or 0)

        workout_min = int(request.POST.get('workout_min') or 0)

        calories = int(request.POST.get('calories') or 0)

        goal = int(request.POST.get('goal') or 0)

        # hour + minute convert to minutes
        workout = (workout_hour * 60) + workout_min

        # save data
        Fitness.objects.create(
            name=name,
            steps=steps,
            workout_minutes=workout,
            calories_burned=calories,
            goal=goal
        )

        # feedback system
        if steps < 3000:
            feedback = "⚠️ Walk more today!"

        elif steps < 7000:
            feedback = "👍 Good job! Keep going!"

        else:
            feedback = "🔥 Excellent! You are very active!"

        # goal check
        if steps >= goal:
            goal_message = "🎉 Congratulations! Goal achieved!"
        else:
            goal_message = f"🚶 {goal - steps} steps more to reach your goal"

    # get all data
    data = Fitness.objects.all()

    total_steps = sum(i.steps for i in data)

    total_calories = sum(i.calories_burned for i in data)

    # chart data
    steps_data = [i.steps for i in data]

    dates = [i.date.strftime("%d-%m") for i in data]

    context = {

        'data': data,

        'total_steps': total_steps,

        'total_calories': total_calories,

        'steps_data': steps_data,

        'dates': dates,

        'feedback': feedback,

        'goal_message': goal_message

    }

    return render(request, 'index.html', context)


# delete record function
def delete_record(request, id):

    record = Fitness.objects.get(id=id)

    record.delete()

    return redirect('/')