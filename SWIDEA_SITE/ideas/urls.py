from django.urls import path
from . import views

urlpatterns = [
    path('', views.idea_list, name='idea-list'),
    path('ideas/create/', views.idea_create, name='idea-create'),
    path('ideas/<int:pk>/', views.idea_detail, name='idea-detail'),
    path('ideas/<int:pk>/update/', views.idea_update, name='idea-update'),
    path('ideas/<int:pk>/delete/', views.idea_delete, name='idea-delete'),

    path('ideas/<int:pk>/star/', views.idea_star, name='idea-star'),
    path('ideas/<int:pk>/interest/', views.idea_interest, name='idea-interest'),
]
