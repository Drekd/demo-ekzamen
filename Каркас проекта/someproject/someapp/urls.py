from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import (
    CourseListView, MyRegistrationView, CustomLoginView,
    RequestCreateView, ProfileListView, AddReviewView
)

urlpatterns = [
    path('', CourseListView.as_view(), name='main'),
    path('register/', MyRegistrationView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='main'), name='logout'),
    path('profile/', ProfileListView.as_view(), name='profile'),
    path('request/create/', RequestCreateView.as_view(), name='create_request'),
    path('review/<int:pk>/', AddReviewView.as_view(), name='add_review'),
]