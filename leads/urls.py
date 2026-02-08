from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .api_views import LeadListCreateAPIView, LeadRetrieveUpdateDestroyAPIView, NoteCreateAPIView

router = DefaultRouter()

urlpatterns = [
    path('', views.lead_list, name='lead_list'),
    path('<int:pk>/', views.lead_detail, name='lead_detail'),
    path('create/', views.lead_create, name='lead_create'),
    path('<int:pk>/update/', views.lead_update, name='lead_update'),
    path('<int:pk>/delete/', views.lead_delete, name='lead_delete'),
    path('api/', include(router.urls)),
    path('api/leads/', LeadListCreateAPIView.as_view(), name='api_lead_list_create'),
    path('api/leads/<int:pk>/', LeadRetrieveUpdateDestroyAPIView.as_view(), name='api_lead_detail'),
    path('api/leads/<int:lead_id>/notes/', NoteCreateAPIView.as_view(), name='api_note_create'),
]
