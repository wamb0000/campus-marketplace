from django.urls import path
from .views import (
    AdminDashboardView,
    AdminListingsView,
    AdminListingDetailView,
    AdminUsersView,
    AdminUserActionView,
    AdminReportsView,
    AdminReportActionView,
    AdminDisputesView,
    AdminDisputeActionView,
    AdminSellersView,
    AdminSellerRevokeView,
)

urlpatterns = [
    path('dashboard/', AdminDashboardView.as_view(), name='admin-dashboard'),
    path('listings/', AdminListingsView.as_view(), name='admin-listings'),
    path('listings/<str:pk>/', AdminListingDetailView.as_view(), name='admin-listing-detail'),
    path('users/', AdminUsersView.as_view(), name='admin-users'),
    path('users/<uuid:pk>/<str:action>/', AdminUserActionView.as_view(), name='admin-user-action'),
    path('reports/', AdminReportsView.as_view(), name='admin-reports'),
    path('reports/<uuid:pk>/<str:action>/', AdminReportActionView.as_view(), name='admin-report-action'),
    path('disputes/', AdminDisputesView.as_view(), name='admin-disputes'),
    path('disputes/<uuid:pk>/<str:action>/', AdminDisputeActionView.as_view(), name='admin-dispute-action'),
    path('sellers/', AdminSellersView.as_view(), name='admin-sellers'),
    path('sellers/<uuid:pk>/revoke/', AdminSellerRevokeView.as_view(), name='admin-seller-revoke'),
]
