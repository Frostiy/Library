
from django.contrib import admin
from django.urls import path

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view),
    path('muallifs/', muallifs_view),
    path('muallif/<int:muallif_id>/', muallif_view),
    path('muallif/<int:muallif_id>/update', muallif_update),
    path('muallif/<int:muallif_id>/delete', muallif_delete),
    path('kitob/', kitob_view),
    path('kitob/<int:kitob_id>', kitoblik_view),
    path('kitob/<int:kitob_id>/update', kitoblik_view),
    path('records/', record_view),
    path('records/<int:record_id>', recordlik_view),
    path('records/<int:record_id>/delete', record_delete_view),
    path('tirik/', tirik_view),
    path('top_3_kitoblar/', top3_sahifa),
    path('top3_muallif_kitoblar/', top3_muallif),
    path("tirik_muallif_kitoblari/", tirik_muallif_kitoblari_view),
    path("badiiy_kitoblar/", badiiy_kitoblar),
    path("kam_kitobli_mualliflar/", minus_on_kitob),
    path('talabalar/', talabalar),
    path('talaba/<int:talaba_id>/', talaba),
    path('talaba/<int:talaba_id>/delete', talaba_delete),


]
