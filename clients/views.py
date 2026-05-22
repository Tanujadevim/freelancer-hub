from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Client, Project, Payment
from .forms import ClientForm, ProjectForm, PaymentForm

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'clients/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'clients/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    clients = Client.objects.filter(user=request.user)
    projects = Project.objects.filter(client__user=request.user)
    payments = Payment.objects.filter(project__client__user=request.user)
    total_clients = clients.count()
    active_projects = projects.filter(status='inprogress').count()
    total_earned = sum(p.amount for p in payments.filter(status='paid'))
    total_unpaid = sum(p.amount for p in payments.filter(status='unpaid'))
    return render(request, 'clients/dashboard.html', {
        'total_clients': total_clients,
        'active_projects': active_projects,
        'total_earned': total_earned,
        'total_unpaid': total_unpaid,
        'recent_projects': projects.order_by('-id')[:5],
    })

@login_required
def client_list(request):
    clients = Client.objects.filter(user=request.user)
    return render(request, 'clients/client_list.html', {'clients': clients})

@login_required
def client_add(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            client = form.save(commit=False)
            client.user = request.user
            client.save()
            return redirect('client_list')
    else:
        form = ClientForm()
    return render(request, 'clients/client_form.html', {'form': form, 'title': 'Add Client'})

@login_required
def client_edit(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            return redirect('client_list')
    else:
        form = ClientForm(instance=client)
    return render(request, 'clients/client_form.html', {'form': form, 'title': 'Edit Client'})

@login_required
def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk, user=request.user)
    if request.method == 'POST':
        client.delete()
        return redirect('client_list')
    return render(request, 'clients/client_confirm_delete.html', {'object': client, 'type': 'Client'})

@login_required
def project_list(request):
    projects = Project.objects.filter(client__user=request.user)
    return render(request, 'clients/project_list.html', {'projects': projects})

@login_required
def project_add(request):
    form = ProjectForm(request.POST or None)
    form.fields['client'].queryset = Client.objects.filter(user=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('project_list')
    return render(request, 'clients/project_form.html', {'form': form, 'title': 'Add Project'})
@login_required
def project_edit(request, pk):
    project = get_object_or_404(Project, pk=pk, client__user=request.user)
    form = ProjectForm(request.POST or None, instance=project)
    form.fields['client'].queryset = Client.objects.filter(user=request.user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('project_list')
    return render(request, 'clients/project_form.html', {'form': form, 'title': 'Edit Project'})
@login_required
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk, client__user=request.user)
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')
    return render(request, 'clients/client_confirm_delete.html', {'object': project, 'type': 'Project'})

@login_required
def payment_list(request):
    payments = Payment.objects.filter(project__client__user=request.user)
    return render(request, 'clients/payment_list.html', {'payments': payments})

@login_required
def payment_add(request):
    form = PaymentForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('payment_list')
    form.fields['project'].queryset = Project.objects.filter(client__user=request.user)
    return render(request, 'clients/payment_form.html', {'form': form, 'title': 'Add Payment'})