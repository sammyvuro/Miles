from django.shortcuts import render, get_object_or_404
from .models import Cake, AboutUs, Contact
from urllib.parse import quote

from urllib.parse import quote


def home(request):
    cakes = Cake.objects.all()

    birthday_cakes = cakes.filter(cake_type='birthday')
    valentine_cakes = cakes.filter(cake_type='valentine')
    gift_cakes = cakes.filter(cake_type='gift')
    congratulation_cakes = cakes.filter(cake_type='congratulation')

    """
        send message by email by the user
    """

    # Add WhatsApp text to every cake
    for cake in cakes:
        cake.whatsapp_text = quote(
            f"Hello, I want to order {cake.name}\n"
            f"Image: {request.build_absolute_uri(cake.image.url)}"
        )

    cake_sections = [
        {"title": "🎂 Birthday Cakes", "cakes": birthday_cakes, "anchor": "birthday"},
        {"title": "❤️ Valentine Cakes", "cakes": valentine_cakes, "anchor": "valentine"},
        {"title": "🎁 Gift Cakes", "cakes": gift_cakes, "anchor": "gift"},
        {"title": "🎉 Congratulation Cakes", "cakes": congratulation_cakes, "anchor": "congratulation"},
    ]

    context = {
        "cake_sections": cake_sections,   # 🔥 THIS WAS MISSING
        "about": AboutUs.objects.first(),
        "contacts": Contact.objects.all(),
    }

    return render(request, "home.html", context)



def cake_detail(request, id):
    cake = get_object_or_404(Cake, id=id)
    image_url = request.build_absolute_uri(cake.image.url)

    message = f"""
        Hello, I want to order this cake
        Name: {cake.name}
        Flavour: {cake.get_flavour_display()}
        Type: {cake.get_cake_type_display()}
        Price: ${cake.price}
        Image: {image_url}
    """

    # Related cakes filtered by the same cake_type, excluding current cake
    related_cakes = Cake.objects.filter(cake_type=cake.cake_type).exclude(id=cake.id)

    # Add WhatsApp text for related cakes
    for c in related_cakes:
        c.whatsapp_text = quote(
            f"Hello, I want to order {c.name}\n"
            f"Image: {request.build_absolute_uri(c.image.url)}"
        )

    context = {
        'cake': cake,
        'whatsapp_message': quote(message),
        'related_cakes': related_cakes
    }

    return render(request, 'cake_detail.html', context)
