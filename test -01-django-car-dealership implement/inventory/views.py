from django.shortcuts import render, get_object_or_404, redirect
from .models import Car
from .forms import EnquiryForm, TestDriveForm

def car_list(request):
    # Only show cars that are not sold
    cars = Car.objects.filter(is_sold=False)

    # Get search parameters from the URL (if the customer used the form)
    make_query = request.GET.get('make')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    sort_by = request.GET.get('sort')

    # Apply filters dynamically
    if make_query:
        cars = cars.filter(make__icontains=make_query)
    if min_price:
        cars = cars.filter(price__gte=min_price)
    if max_price:
        cars = cars.filter(price__lte=max_price)
        
    # Apply sorting
    if sort_by == 'price_asc':
        cars = cars.order_by('price')
    elif sort_by == 'price_desc':
        cars = cars.order_by('-price')

    return render(request, 'inventory/car_list.html', {'cars': cars})

def car_detail(request, car_id):
    # Fetch the specific car or return a 404 error if it doesn't exist
    car = get_object_or_404(Car, id=car_id)
    
    # Handle the Test Drive form submission
    if request.method == 'POST':
        form = TestDriveForm(request.POST)
        if form.is_valid():
            test_drive = form.save(commit=False)
            test_drive.car = car # Link the test drive to this specific car
            test_drive.save()
            return redirect('car_list') # Send user back to the main list after booking
    else:
        form = TestDriveForm()

    return render(request, 'inventory/car_detail.html', {'car': car, 'form': form})

def general_enquiry(request):
    # Handle the General Enquiry form submission
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('car_list')
    else:
        form = EnquiryForm()
        
    return render(request, 'inventory/enquiry.html', {'form': form})