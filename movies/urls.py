
from django.urls import path
from . import views
from . import views_petition

urlpatterns = [
    path('', views.index, name='movies.index'),
    path('<int:id>/', views.show, name='movies.show'),
    path('<int:id>/review/create/', views.create_review, name='movies.create_review'),
    path('<int:id>/review/<int:review_id>/edit/', views.edit_review, name='movies.edit_review'),
    path('<int:id>/review/<int:review_id>/delete/', views.delete_review, name='movies.delete_review'),
    # Petition URLs
    path('petitions/', views_petition.petition_list, name='petition_list'),
    path('petitions/create/', views_petition.petition_create, name='petition_create'),
    path('petitions/<int:petition_id>/vote/', views_petition.petition_vote, name='petition_vote'),
]