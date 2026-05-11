from django.shortcuts import render, get_object_or_404, redirect
from .models import Car, Reservation, User, Location, Notification
from django.db.models import Q, Count, Sum
from django.contrib.auth import login
from .forms import UserRegistrationForm, CarForm, LocationForm, ReservationForm
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import date

def home(request):
    featured_cars = Car.objects.filter(en_vedette=True)
    all_cars = Car.objects.filter(statut='disponible')[:6]
    return render(request, 'car/index.html', {
        'featuredCars': featured_cars,
        'cars': all_cars,
    })

def car_list(request):
    categorie = request.GET.get('categorie')
    carburant = request.GET.get('carburant')
    transmission = request.GET.get('transmission')

    cars = Car.objects.all()
    if categorie:
        cars = cars.filter(categorie=categorie)
    if carburant:
        cars = cars.filter(carburant=carburant)
    if transmission:
        cars = cars.filter(transmission=transmission)

    return render(request, 'car/list.html', {
        'cars': cars,
        'filters': {
            'categorie': categorie,
            'carburant': carburant,
            'transmission': transmission,
        },
    })

def car_show(request, car_id):
    car = get_object_or_404(Car, pk=car_id)
    return render(request, 'car/show.html', {
        'car': car,
    })

@login_required
def reservation_new(request, car_id):
    car = get_object_or_404(Car, pk=car_id)
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.car = car
            
            # Calculate total price
            delta = reservation.date_fin - reservation.date_debut
            days = delta.days
            if days <= 0:
                days = 1 # Minimum 1 day
            
            reservation.prix_total = car.prix_journalier * days
            reservation.save()

            # Notifier les administrateurs
            admins = User.objects.filter(is_staff=True)
            for admin in admins:
                Notification.objects.create(
                    user=admin,
                    message=f"Nouvelle demande de réservation pour {car.modele} par {request.user.prenom} {request.user.nom}.",
                    link='/admin-dashboard/reservations/'
                )
            
            messages.success(request, f'Votre réservation pour la {car.modele} a été enregistrée !')
            return redirect('app_mes_reservations')
    else:
        form = ReservationForm()
    
    return render(request, 'car/reservation_new.html', {
        'car': car,
        'form': form
    })

@login_required
def mes_reservations(request):
    reservations = Reservation.objects.filter(user=request.user).select_related('car').order_by('-created_at')
    return render(request, 'car/mes_reservations.html', {
        'reservations': reservations
    })

@staff_member_required
def admin_dashboard(request):
    total_cars = Car.objects.count()
    total_users = User.objects.count()
    total_reservations = Reservation.objects.count()
    total_locations = Location.objects.count()
    recent_reservations = Reservation.objects.select_related('user', 'car').order_by('-created_at')[:5]
    
    # Get some stats for the dashboard
    cars_by_status = Car.objects.values('statut').annotate(count=Count('statut'))
    
    return render(request, 'admin/dashboard.html', {
        'total_cars': total_cars,
        'total_users': total_users,
        'total_reservations': total_reservations,
        'total_locations': total_locations,
        'recent_reservations': recent_reservations,
        'cars_by_status': cars_by_status,
    })

@staff_member_required
def admin_car_list(request):
    cars = Car.objects.all().order_by('-id')
    return render(request, 'admin/car_list.html', {'cars': cars})

@staff_member_required
def admin_car_add(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Véhicule ajouté avec succès !')
            return redirect('admin_car_list')
    else:
        form = CarForm()
    return render(request, 'admin/car_add.html', {'form': form})

@staff_member_required
def admin_car_edit(request, car_id):
    car = get_object_or_404(Car, pk=car_id)
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, 'Véhicule mis à jour avec succès !')
            return redirect('admin_car_list')
    else:
        form = CarForm(instance=car)
    return render(request, 'admin/car_add.html', {'form': form, 'is_edit': True, 'car': car})

@staff_member_required
def admin_car_delete(request, car_id):
    car = get_object_or_404(Car, pk=car_id)
    car.delete()
    messages.success(request, 'Véhicule supprimé avec succès !')
    return redirect('admin_car_list')

@staff_member_required
def admin_user_list(request):
    users = User.objects.all().order_by('-date_joined')
    return render(request, 'admin/user_list.html', {'users': users})

@staff_member_required
def admin_user_delete(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if not user.is_staff:
        user.delete()
        messages.success(request, 'Utilisateur supprimé avec succès !')
    else:
        messages.error(request, 'Impossible de supprimer un administrateur.')
    return redirect('admin_user_list')

@staff_member_required
def admin_location_list(request):
    locations = Location.objects.all()
    if request.method == 'POST':
        form = LocationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Lieu ajouté avec succès !')
            return redirect('admin_location_list')
    else:
        form = LocationForm()
    return render(request, 'admin/location_list.html', {'locations': locations, 'form': form})

@staff_member_required
def admin_reservation_list(request):
    reservations = Reservation.objects.select_related('user', 'car').all().order_by('-created_at')
    return render(request, 'admin/reservation_list.html', {'reservations': reservations})

@staff_member_required
def admin_reservation_update_status(request, res_id):
    reservation = get_object_or_404(Reservation, pk=res_id)
    new_statut = request.GET.get('statut')
    if new_statut in ['confirmee', 'annulee', 'en_attente']:
        reservation.statut = new_statut
        reservation.save()

        # Notifier l'utilisateur
        Notification.objects.create(
            user=reservation.user,
            message=f"Le statut de votre réservation pour {reservation.car.modele} a été mis à jour : {reservation.get_statut_display()}.",
            link='/mes-reservations/'
        )

        messages.success(request, f'Statut de la réservation #{reservation.id} mis à jour.')
    return redirect('admin_reservation_list')

@login_required
def mark_notification_read(request, notif_id):
    notification = get_object_or_404(Notification, pk=notif_id, user=request.user)
    notification.is_read = True
    notification.save()
    if notification.link:
        return redirect(notification.link)
    return redirect('app_home')

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('app_home')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})
