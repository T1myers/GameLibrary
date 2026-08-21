from django.shortcuts import render, redirect
from .forms import GameForm
from .models import Game
from .api import get_cover
def game_list(request):
    search = request.GET.get('search', '')

    if search:
        games = Game.objects.filter(title__icontains=search)
    else:
        games = Game.objects.all()
    
    return render(request, 'games/game_list.html', {'games': games})

def add_game(request):
        form = GameForm()
        if request.method == 'POST':
            form = GameForm(request.POST)

            if form.is_valid():
                game = form.save()
                cover,background = get_cover(game.title)
                game.cover_url =cover
                game.background_url = background
                game.save()
                return redirect('/')
        return render(request, 'games/add_game.html', {'form':form})

def edit_game(request, game_id):
    game = Game.objects.get(id=game_id)
    form = GameForm(instance=game)
    if request.method =='POST':
        form= GameForm(request.POST,instance=game)
        if form.is_valid():
            cover,background = get_cover(game.title)
            game.cover_url = cover
            game.background_url = background
            game.save()
            return redirect('/')
    return render(request, 'games/add_game.html', {'form':form,'game':game})

def delete_game(request, game_id):
    game = Game.objects.get(id=game_id)
    if request.method =='POST':
        game.delete()
        return redirect('/')

def game_detail(request, game_id):
    game = Game.objects.get(id=game_id)
    return render(request, 'games/game_detail.html', {'game':game})

def change_bg(request, game_id):
    game = Game.objects.get(id=game_id)
    cover,background= get_cover(game.title)
    game.background_url=background
    game.save()
    return render(request, 'games/game_detail.html', {'game':game})