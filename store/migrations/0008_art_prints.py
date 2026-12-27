from django.db import migrations

PRINTS = [
    ('Crystal Bee Print', '22.00', None, 'print-bee.jpg', 'Art print, 30 x 30 cm. Original image created with the AI studio of siisi.online.'),
    ('Hong Kong Night Print', '25.00', '20.00', 'print-hong-kong.jpg', 'Art print, 40 x 30 cm. Original image created with the AI studio of siisi.online.'),
]


def load(apps, schema_editor):
    category, _ = apps.get_model('store', 'Category').objects.get_or_create(name='Art prints')
    for name, price, sale, image, text in PRINTS:
        apps.get_model('store', 'Product').objects.update_or_create(name=name, defaults={
            'category': category, 'price': price, 'image': 'uploads/products/demo-' + image, 'description': text,
            'is_sale': bool(sale), 'sale_price': sale or 0})


class Migration(migrations.Migration):

    dependencies = [('store', '0007_demo_catalogue')]

    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
