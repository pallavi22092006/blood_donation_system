from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('', views.home, name='home'),

    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Donor CRUD
    path('donors/', views.DonorListView.as_view(), name='donor-list'),
    path('donors/add/', views.DonorCreateView.as_view(), name='donor-add'),
    path('donors/<int:pk>/', views.DonorDetailView.as_view(), name='donor-detail'),
    path('donors/<int:pk>/edit/', views.DonorUpdateView.as_view(), name='donor-edit'),
    path('donors/<int:pk>/delete/', views.DonorDeleteView.as_view(), name='donor-delete'),

    # Blood Request CRUD
    path('requests/', views.RequestListView.as_view(), name='request-list'),
    path('requests/add/', views.RequestCreateView.as_view(), name='request-add'),
    path('requests/<int:pk>/', views.RequestDetailView.as_view(), name='request-detail'),
    path('requests/<int:pk>/edit/', views.RequestUpdateView.as_view(), name='request-edit'),
    path('requests/<int:pk>/delete/', views.RequestDeleteView.as_view(), name='request-delete'),
]
