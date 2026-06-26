from django.shortcuts import render

from .models import Club, Player


# Create your views here.
def clubs(request):
    clubs = Club.objects.all()
    return render(request, 'clubs.html', {'clubs': clubs})

def club_players(request, club_id):
    players = Player.objects.filter(club_id=club_id)
    return render(request, 'players.html', {'players': players})

def player_info(request, player_id):
    player = Player.objects.get(id=player_id)
    return render(request, 'player.html', {'player': player})
