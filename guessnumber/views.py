import random

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import GuessForm
from .models import Game, Try


def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("index")
    return render(request, "registration/register.html", {"form": form})


@login_required
def index(request):
    games = request.user.games.order_by("-created_at")
    return render(request, "guessnumber/index.html", {"games": games})


@login_required
@require_POST
def new_game(request):
    game = Game.objects.create(user=request.user, number=random.randint(1, 100))
    return redirect("game_detail", pk=game.pk)


@login_required
def game_detail(request, pk):
    game = get_object_or_404(Game, pk=pk, user=request.user)
    finished = game.is_finished
    form = GuessForm(request.POST or None)

    if not finished and request.method == "POST" and form.is_valid():
        guess = form.cleaned_data["guess"]
        if guess < game.number:
            result = Try.Result.HIGHER
        elif guess > game.number:
            result = Try.Result.LOWER
        else:
            result = Try.Result.CORRECT
        Try.objects.create(game=game, guess=guess, result=result)
        return redirect("game_detail", pk=game.pk)

    context = {
        "game": game,
        "finished": finished,
        "form": form,
        "tries": game.tries.order_by("created_at"),
    }
    return render(request, "guessnumber/game.html", context)