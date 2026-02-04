from django.contrib import admin
from .models import Cake, AboutUs, Contact

# --------------------------
# Cake Admin
# --------------------------
@admin.register(Cake)
class CakeAdmin(admin.ModelAdmin):
    list_display = ['name', 'flavour', 'cake_type', 'price', 'image_preview']
    search_fields = ['name', 'flavour', 'cake_type']
    list_filter = ['cake_type', 'flavour']
    ordering = ['name']
    readonly_fields = ['image_preview']

    # Show a small preview of the cake image
    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="80" height="80" style="object-fit:cover; border-radius:5px;" />'
        return "-"
    image_preview.short_description = 'Image'
    image_preview.allow_tags = True

# --------------------------
# AboutUs Admin
# --------------------------
@admin.register(AboutUs)
class AboutUsAdmin(admin.ModelAdmin):
    list_display = ['title', 'image_preview']
    search_fields = ['title']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="100" height="80" style="object-fit:cover; border-radius:5px;" />'
        return "-"
    image_preview.short_description = 'Image'
    image_preview.allow_tags = True

# --------------------------
# Contact Admin
# --------------------------
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['firstname', 'lastname', 'position', 'email', 'phone', 'whatsapp', 'image_preview']
    search_fields = ['firstname', 'lastname', 'email', 'phone', 'whatsapp']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="60" height="60" style="object-fit:cover; border-radius:50%;" />'
        return "-"
    image_preview.short_description = 'Photo'
    image_preview.allow_tags = True

# --------------------------
# Admin site branding
# --------------------------
admin.site.site_header = 'Miles Food Cakes Admin'
admin.site.site_title = 'Miles Food Cakes'
admin.site.index_title = 'Manage Cakes, About Us & Contacts'
