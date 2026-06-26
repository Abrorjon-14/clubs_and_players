from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from .views import clubs, club_players,player_info


urlpatterns = [
    path('', clubs, name='clubs'),
    path('club/<int:club_id>/', club_players, name='club_players'),
    path('player/<int:player_id>/', player_info, name='player_info'),
]
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)