from django.shortcuts import render, get_object_or_404, redirect
from .models import Organization, Donation
from .forms import DonationForm
from django.db.models import Q # Потрібно для складних пошукових запитів

def org_list(request):
    # Отримуємо всі організації
    organizations = Organization.objects.all()
    
    # 1. Фільтрація та Пошук
    query = request.GET.get('search')
    if query:
        # Шукаємо збори, де назва або опис містять текст запиту
        # Q дозволяє шукати одночасно в кількох полях
        organizations = Organization.objects.filter(
            Q(donations__title__icontains=query) | 
            Q(donations__description__icontains=query) |
            Q(name__icontains=query)
        ).distinct()

    # 2. Сортування
    sort = request.GET.get('sort')
    if sort == 'volunteers':
        organizations = organizations.order_by('-volunteer_count') # Від більшого до меншого
    elif sort == 'name':
        organizations = organizations.order_by('name')

    context = {
        'organizations': organizations,
        'current_query': query,
    }
    return render(request, 'organizations/list.html', context)

# Створення збору
def donation_create(request):
    if request.method == "POST":
        form = DonationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('org_list')
    else:
        form = DonationForm()
    return render(request, 'organizations/donation_form.html', {'form': form, 'title': 'Створити збір'})

# Редагування збору
def donation_edit(request, pk):
    donation = get_object_or_404(Donation, pk=pk)
    if request.method == "POST":
        form = DonationForm(request.POST, instance=donation)
        if form.is_valid():
            form.save()
            return redirect('org_list')
    else:
        form = DonationForm(instance=donation)
    return render(request, 'organizations/donation_form.html', {'form': form, 'title': 'Редагувати збір'})

# Видалення збору
def donation_delete(request, pk):
    donation = get_object_or_404(Donation, pk=pk)
    if request.method == "POST":
        donation.delete()
        return redirect('org_list')
    return render(request, 'organizations/donation_confirm_delete.html', {'donation': donation})

def org_reports(request):
    organizations = Organization.objects.all()
    
    # Дані для графіка: назви організацій та кількість їхніх волонтерів
    labels = [org.name for org in organizations]
    volunteer_data = [org.volunteer_count for org in organizations]
    
    # Дані для фінансового звіту (сума всіх зборів)
    donations = Donation.objects.all()
    
    context = {
        'labels': labels,
        'volunteer_data': volunteer_data,
        'donations': donations,
    }
    return render(request, 'organizations/reports.html', context)