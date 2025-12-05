from django.shortcuts import render, redirect, get_object_or_404
from .models import Delivery, DeliveryItem, DeliveryStatus
from django.db.models import Q

def index(request):
    query = request.GET.get('q', '')
    if query:
        deliveries = Delivery.objects.filter(
            Q(customer_name__icontains=query) |
            Q(address__icontains=query) |
            Q(phone_number__icontains=query)
        ).distinct()
    else:
        deliveries = Delivery.objects.all()

    context = {
        'deliveries': deliveries,
        'query': query
    }
    return render(request, 'delivery/index.html', context)


def delivery_detail(request, delivery_id):
    delivery = get_object_or_404(Delivery, pk=delivery_id)
    items = delivery.items.all()
    status_updates = delivery.status_updates.all()

    context = {
        'delivery': delivery,
        'items': items,
        'status_updates': status_updates
    }
    return render(request, 'delivery/detail.html', context)


def add_delivery(request):
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        address = request.POST.get('address')
        phone_number = request.POST.get('phone_number')

        delivery = Delivery.objects.create(
            customer_name=customer_name,
            address=address,
            phone_number=phone_number
        )

        return redirect('delivery:delivery_detail', delivery_id=delivery.delivery_id)

    return render(request, 'delivery/add_delivery.html')


def update_delivery_status(request, delivery_id):
    delivery = get_object_or_404(Delivery, pk=delivery_id)

    if request.method == 'POST':
        status = request.POST.get('status')
        DeliveryStatus.objects.create(delivery=delivery, status=status)
        return redirect('delivery:delivery_detail', delivery_id=delivery.delivery_id)

    return render(request, 'delivery/update_status.html', {'delivery': delivery})


def delete_delivery(request, delivery_id):
    delivery = get_object_or_404(Delivery, pk=delivery_id)

    if request.method == 'POST':
        delivery.delete()
        return redirect('delivery:index')

    return render(request, 'delivery/delete_delivery.html', {'delivery': delivery})
