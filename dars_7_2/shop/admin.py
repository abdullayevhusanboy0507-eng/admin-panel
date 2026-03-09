from django.contrib import admin
from django.utils.safestring import mark_safe  

from .models import Category, Additional, Product, ProductImage, Comment


admin.site.site_header = "BURGER_HOUSE"
admin.site.site_title = "BURGER_HOUSE"
admin.site.index_title = "Welcome to BURGER_HOUSE admin panel"


class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'preparation_time', 'get_images')
    list_editable = ('price', 'category', 'preparation_time')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    inlines = [ProductImageInline]
    prepopulated_fields = {'slug': ('name',)}
    
    def get_images(self, obj):
        images = ProductImage.objects.filter(product=obj)
        if images:
            product_image = images[0]
            return mark_safe(f'<img src="{product_image.image.url}" width="100" height="100" />')
        return "No Image"


admin.site.register([Category, Additional, Comment])