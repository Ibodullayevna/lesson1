from django.urls import path
# config.urls importi butunlay olib tashlandi
from .views import PostListView, PostDetailView  # '*' o'rniga aniq import qilish yaxshi amaliyot

urlpatterns = [
    path('', PostListView.as_view(), name='home'),  # as_view() to'g'rilandi
    path('detail/<slug:slug>/', PostDetailView.as_view(), name='post_detail'),  # PostDetailView imlosi to'g'rilandi
]