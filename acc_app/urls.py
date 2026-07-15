from django.urls import path
from acc_app import views


urlpatterns = [
    path('', views.AccountView.as_view()),
    path('create_acc/', views.AccountView.as_view()),
    path("accounts/update/", views.AccountUpdateView.as_view()), # PUT
    path("accounts/patch/", views.AccountPatchView.as_view()),   # PATCH
]