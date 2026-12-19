from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from store.models import Category, Product

class Command(BaseCommand):
    help = 'Seed the database with sample data'

    def handle(self, *args, **options):
        # Set admin password
        try:
            user = User.objects.get(username='admin')
            user.set_password('admin123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Admin password set to admin123'))
        except User.DoesNotExist:
            User.objects.create_superuser('admin', 'admin@codealpha.tech', 'admin123')
            self.stdout.write(self.style.SUCCESS('Admin user created'))

        # Create categories
        categories_data = [
            {'name': 'Electronics', 'slug': 'electronics', 'description': 'Gadgets and electronic devices'},
            {'name': 'Clothing', 'slug': 'clothing', 'description': 'Fashion and apparel'},
            {'name': 'Home & Living', 'slug': 'home-living', 'description': 'Home decor and essentials'},
            {'name': 'Books', 'slug': 'books', 'description': 'Books and educational materials'},
            {'name': 'Sports', 'slug': 'sports', 'description': 'Sports equipment and accessories'},
        ]
        
        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat.slug] = cat
            if created:
                self.stdout.write(f'  Created category: {cat.name}')

        # Create products
        products_data = [
            {
                'category': 'electronics',
                'name': 'Wireless Bluetooth Headphones',
                'slug': 'wireless-bluetooth-headphones',
                'description': 'Premium wireless headphones with active noise cancellation, 30-hour battery life, and crystal-clear sound quality. Features comfortable ear cushions and foldable design for easy portability.',
                'price': 2999,
                'compare_price': 4999,
                'stock': 50,
                'featured': True,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&h=500&fit=crop',
            },
            {
                'category': 'electronics',
                'name': 'Smart Watch Pro',
                'slug': 'smart-watch-pro',
                'description': 'Advanced smartwatch with health monitoring, GPS tracking, heart rate sensor, sleep analysis, and 7-day battery life. Water resistant with AMOLED display.',
                'price': 4999,
                'compare_price': 7999,
                'stock': 30,
                'featured': True,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&h=500&fit=crop',
            },
            {
                'category': 'electronics',
                'name': 'USB-C Fast Charger 65W',
                'slug': 'usb-c-fast-charger',
                'description': 'GaN technology fast charger compatible with laptops, phones, and tablets. Compact design with multiple ports for simultaneous charging.',
                'price': 1499,
                'compare_price': 2499,
                'stock': 100,
                'featured': False,
                'image_url': 'https://images.unsplash.com/photo-1583863788434-e58a36330cf0?w=500&h=500&fit=crop',
            },
            {
                'category': 'clothing',
                'name': 'Classic Cotton T-Shirt',
                'slug': 'classic-cotton-tshirt',
                'description': 'Premium 100% organic cotton t-shirt with a comfortable fit. Available in multiple colors. Pre-shrunk fabric with reinforced stitching for durability.',
                'price': 799,
                'compare_price': 1299,
                'stock': 200,
                'featured': True,
                'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500&h=500&fit=crop',
            },
            {
                'category': 'clothing',
                'name': 'Denim Jacket - Vintage Wash',
                'slug': 'denim-jacket-vintage',
                'description': 'Classic denim jacket with a vintage wash finish. Features brass buttons, chest pockets, and adjustable waist tabs. A timeless wardrobe essential.',
                'price': 2499,
                'compare_price': 3999,
                'stock': 40,
                'featured': True,
                'image_url': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=500&h=500&fit=crop',
            },
            {
                'category': 'clothing',
                'name': 'Running Shoes Ultra',
                'slug': 'running-shoes-ultra',
                'description': 'Lightweight running shoes with responsive cushioning. Breathable mesh upper with reinforced heel support. Perfect for daily runs and workouts.',
                'price': 3999,
                'compare_price': 5999,
                'stock': 60,
                'featured': False,
                'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&h=500&fit=crop',
            },
            {
                'category': 'home-living',
                'name': 'Scented Candle Set',
                'slug': 'scented-candle-set',
                'description': 'Set of 3 premium scented candles with natural soy wax. Long-lasting 40-hour burn time each. Available in vanilla, lavender, and ocean breeze.',
                'price': 899,
                'compare_price': 1499,
                'stock': 80,
                'featured': False,
                'image_url': 'https://images.unsplash.com/photo-1603006905003-be475563bc59?w=500&h=500&fit=crop',
            },
            {
                'category': 'home-living',
                'name': 'Minimalist Wall Clock',
                'slug': 'minimalist-wall-clock',
                'description': 'Modern minimalist wall clock with silent quartz movement. Large 12-inch diameter with clear numbers. Battery operated and easy to mount.',
                'price': 1299,
                'compare_price': 1999,
                'stock': 45,
                'featured': True,
                'image_url': 'https://images.unsplash.com/photo-1563861826100-9cb8680cb0b3?w=500&h=500&fit=crop',
            },
            {
                'category': 'books',
                'name': 'The Art of Programming',
                'slug': 'art-of-programming',
                'description': 'Comprehensive guide to modern programming concepts. Covers algorithms, data structures, design patterns, and best practices with practical examples.',
                'price': 599,
                'compare_price': 999,
                'stock': 150,
                'featured': False,
                'image_url': 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=500&h=500&fit=crop',
            },
            {
                'category': 'books',
                'name': 'Creative Design Thinking',
                'slug': 'creative-design-thinking',
                'description': 'Explore the principles of design thinking and creative problem-solving. Includes case studies, exercises, and frameworks for innovation.',
                'price': 449,
                'compare_price': 799,
                'stock': 120,
                'featured': False,
                'image_url': 'https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=500&h=500&fit=crop',
            },
            {
                'category': 'sports',
                'name': 'Yoga Mat Premium',
                'slug': 'yoga-mat-premium',
                'description': 'Extra thick 6mm premium yoga mat with non-slip surface. Eco-friendly TPE material with carrying strap. Perfect for yoga, pilates, and stretching.',
                'price': 1499,
                'compare_price': 2499,
                'stock': 70,
                'featured': True,
                'image_url': 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=500&h=500&fit=crop',
            },
            {
                'category': 'sports',
                'name': 'Resistance Bands Set',
                'slug': 'resistance-bands-set',
                'description': 'Set of 5 resistance bands with different tension levels. Includes door anchor, ankle straps, and carrying bag. Ideal for home workouts and rehabilitation.',
                'price': 599,
                'compare_price': 999,
                'stock': 90,
                'featured': False,
                'image_url': 'https://images.unsplash.com/photo-1598289431512-b97b0917affc?w=500&h=500&fit=crop',
            },
        ]

        for prod_data in products_data:
            cat_slug = prod_data.pop('category')
            prod, created = Product.objects.get_or_create(
                slug=prod_data['slug'],
                defaults={**prod_data, 'category': categories[cat_slug]}
            )
            if created:
                self.stdout.write(f'  Created product: {prod.name}')

        self.stdout.write(self.style.SUCCESS('\nDatabase seeded successfully!'))
        self.stdout.write(self.style.SUCCESS('Admin login: username="admin" password="admin123"'))

