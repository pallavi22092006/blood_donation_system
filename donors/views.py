from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)

from .forms import RegisterForm, DonorForm, BloodRequestForm
from .models import Donor, BloodRequest, BLOOD_GROUP_CHOICES


def home(request):
    """Public landing page."""
    total_donors = Donor.objects.count()
    total_requests = BloodRequest.objects.filter(status='PENDING').count()
    return render(request, 'donors/home.html', {
        'total_donors': total_donors,
        'total_requests': total_requests,
    })


# ---------------------------------------------------------------------------
# Authentication views
# ---------------------------------------------------------------------------

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome!')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'donors/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                next_url = request.GET.get('next')
                return redirect(next_url or 'dashboard')
        messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'donors/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

@login_required
def dashboard(request):
    donors = Donor.objects.all()
    requests_qs = BloodRequest.objects.all()

    blood_group_counts = (
        donors.values('blood_group')
        .annotate(total=Count('id'))
        .order_by('blood_group')
    )
    # Ensure every blood group shows, even with zero donors
    counts_map = {row['blood_group']: row['total'] for row in blood_group_counts}
    blood_group_summary = [
        {'group': code, 'label': label, 'total': counts_map.get(code, 0)}
        for code, label in BLOOD_GROUP_CHOICES
    ]

    context = {
        'total_donors': donors.count(),
        'available_donors': donors.filter(is_available=True).count(),
        'total_requests': requests_qs.count(),
        'pending_requests': requests_qs.filter(status='PENDING').count(),
        'fulfilled_requests': requests_qs.filter(status='FULFILLED').count(),
        'blood_group_summary': blood_group_summary,
        'recent_donors': donors.order_by('-created_at')[:5],
        'recent_requests': requests_qs.order_by('-created_at')[:5],
    }
    return render(request, 'donors/dashboard.html', context)


# ---------------------------------------------------------------------------
# Donor CRUD
# ---------------------------------------------------------------------------

class DonorListView(LoginRequiredMixin, ListView):
    model = Donor
    template_name = 'donors/donor_list.html'
    context_object_name = 'donors'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.GET.get('q')
        blood_group = self.request.GET.get('blood_group')
        if search:
            qs = qs.filter(
                Q(full_name__icontains=search) |
                Q(city__icontains=search) |
                Q(phone_number__icontains=search)
            )
        if blood_group:
            qs = qs.filter(blood_group=blood_group)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['blood_group_choices'] = BLOOD_GROUP_CHOICES
        context['search_query'] = self.request.GET.get('q', '')
        context['selected_group'] = self.request.GET.get('blood_group', '')
        return context


class DonorDetailView(LoginRequiredMixin, DetailView):
    model = Donor
    template_name = 'donors/donor_detail.html'
    context_object_name = 'donor'


class DonorCreateView(LoginRequiredMixin, CreateView):
    model = Donor
    form_class = DonorForm
    template_name = 'donors/donor_form.html'
    success_url = reverse_lazy('donor-list')

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Donor added successfully.')
        return super().form_valid(form)


class DonorUpdateView(LoginRequiredMixin, UpdateView):
    model = Donor
    form_class = DonorForm
    template_name = 'donors/donor_form.html'
    success_url = reverse_lazy('donor-list')

    def form_valid(self, form):
        messages.success(self.request, 'Donor updated successfully.')
        return super().form_valid(form)


class DonorDeleteView(LoginRequiredMixin, DeleteView):
    model = Donor
    template_name = 'donors/donor_confirm_delete.html'
    success_url = reverse_lazy('donor-list')

    def form_valid(self, form):
        messages.success(self.request, 'Donor deleted.')
        return super().form_valid(form)


# ---------------------------------------------------------------------------
# Blood Request CRUD
# ---------------------------------------------------------------------------

class RequestListView(LoginRequiredMixin, ListView):
    model = BloodRequest
    template_name = 'donors/request_list.html'
    context_object_name = 'requests'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        status = self.request.GET.get('status')
        if status:
            qs = qs.filter(status=status)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_choices'] = BloodRequest._meta.get_field('status').choices
        context['selected_status'] = self.request.GET.get('status', '')
        return context


class RequestDetailView(LoginRequiredMixin, DetailView):
    model = BloodRequest
    template_name = 'donors/request_detail.html'
    context_object_name = 'blood_request'


class RequestCreateView(LoginRequiredMixin, CreateView):
    model = BloodRequest
    form_class = BloodRequestForm
    template_name = 'donors/request_form.html'
    success_url = reverse_lazy('request-list')

    def form_valid(self, form):
        form.instance.requested_by = self.request.user
        messages.success(self.request, 'Blood request submitted.')
        return super().form_valid(form)


class RequestUpdateView(LoginRequiredMixin, UpdateView):
    model = BloodRequest
    form_class = BloodRequestForm
    template_name = 'donors/request_form.html'
    success_url = reverse_lazy('request-list')

    def form_valid(self, form):
        messages.success(self.request, 'Blood request updated.')
        return super().form_valid(form)


class RequestDeleteView(LoginRequiredMixin, DeleteView):
    model = BloodRequest
    template_name = 'donors/request_confirm_delete.html'
    success_url = reverse_lazy('request-list')

    def form_valid(self, form):
        messages.success(self.request, 'Blood request deleted.')
        return super().form_valid(form)
