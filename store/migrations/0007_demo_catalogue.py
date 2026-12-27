from django.db import migrations

P = 'uploads/products/demo-'
CATALOGUE = [
    # name, category, price, sale price, image, description
    ('Developer Mug', 'Desk', '12.90', None, 'mug.jpg', 'Ceramic mug, 350 ml. Dishwasher safe, for coffee or tea during long coding sessions.'),
    ('A5 Notebook', 'Desk', '9.50', None, 'notebook.jpg', 'Hard cover, 160 dotted pages and an elastic band to keep your ideas together.'),
    ('Code T-Shirt', 'Clothing', '24.00', '19.00', 'tshirt.jpg', 'Soft organic cotton T-shirt with a small code print. Unisex fit.'),
    ('Canvas Tote Bag', 'Accessories', '15.00', None, 'bag.jpg', 'Strong canvas bag with long handles, big enough for a 15-inch laptop.'),
    ('LED Desk Lamp', 'Desk', '39.00', None, 'lamp.jpg', 'Adjustable lamp with warm and cold light, and three levels of brightness.'),
    ('Wireless Headphones', 'Accessories', '79.00', '59.00', 'headphones.jpg', 'Over-ear Bluetooth headphones with up to 30 hours of battery life.'),
]
OLD = ['Meduversal', 'Horse', '·SìįSí·Dbt·']


def load(apps, schema_editor):
    Product = apps.get_model('store', 'Product')
    Category = apps.get_model('store', 'Category')
    Product.objects.filter(name__in=OLD).delete()
    for name, cat, price, sale, image, text in CATALOGUE:
        category, _ = Category.objects.get_or_create(name=cat)
        Product.objects.update_or_create(name=name, defaults={
            'category': category, 'price': price, 'image': P + image, 'description': text,
            'is_sale': bool(sale), 'sale_price': sale or 0})
    Category.objects.filter(name__in=['SuperNatural', 'Animal', 'Virtual'], product__isnull=True).delete()


class Migration(migrations.Migration):

    dependencies = [('store', '0006_alter_product_category')]

    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
