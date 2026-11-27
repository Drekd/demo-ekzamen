from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Request, Course
from .forms import UserWithPhoneCreationForm, RequestForm

class CourseListView(ListView):
    model = Course
    template_name = 'main.html'
    context_object_name = 'courses'

class MyRegistrationView(CreateView):
    form_class = UserWithPhoneCreationForm
    template_name = 'registration.html'
    success_url = reverse_lazy('login')

class CustomLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

class RequestCreateView(LoginRequiredMixin, CreateView):
    model = Request
    form_class = RequestForm
    template_name = 'request_form.html'
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ProfileListView(LoginRequiredMixin, ListView):
    model = Request
    template_name = 'profile.html'
    context_object_name = 'requests'

    def get_queryset(self):
        return Request.objects.filter(user=self.request.user).order_by('-created_at')

class AddReviewView(LoginRequiredMixin, UpdateView):
    model = Request
    fields = ['review']
    template_name = 'add_review.html'
    success_url = reverse_lazy('profile')

    def get_queryset(self):
        return Request.objects.filter(user=self.request.user, status='Обучение завершено')