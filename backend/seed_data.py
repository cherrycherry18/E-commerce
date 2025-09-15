from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
import crud

def create_sample_products():
    """Create sample products for the e-commerce store"""
    
    # Sample products data
    products_data = [
        # MOBILES (15 products)
        {
            "name": "iPhone 15 Pro Max",
            "description": "Latest iPhone with A17 Pro chip, 48MP camera, titanium design, and 5x optical zoom. Perfect for photography and gaming enthusiasts.",
            "price": 149999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?auto=format&fit=crop&w=400&q=80",
            "rating": 4.8,
            "reviews_count": 1250,
            "brand": "Apple",
            "stock": 50
        },
        {
            "name": "Samsung Galaxy S24 Ultra",
            "description": "Premium Android flagship with S Pen, 200MP camera, AI features, and 5000mAh battery. Ultimate productivity device.",
            "price": 129999.00,
            "category": "Mobiles",
            "image_url": "https://images.samsung.com/is/image/samsung/p6pim/latin_en/sm-a266mzkdtpa/gallery/latin-en-galaxy-a26-5g-sm-a266-544347-sm-a266mzkdtpa-thumb-545857051?$216_216_PNG$",
            "rating": 4.7,
            "reviews_count": 890,
            "brand": "Samsung",
            "stock": 30
        },
        {
            "name": "OnePlus 12",
            "description": "Flagship killer with Snapdragon 8 Gen 3, 100W fast charging, and Hasselblad camera system.",
            "price": 69999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1601784551446-20c9e07cdbdb?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8N3x8bW9iaWxlJTIwcGhvbmV8ZW58MHx8MHx8fDA%3D",
            "rating": 4.6,
            "reviews_count": 650,
            "brand": "OnePlus",
            "stock": 25
        },
        {
            "name": "Google Pixel 8 Pro",
            "description": "AI-powered smartphone with advanced computational photography and Google's latest Tensor chip.",
            "price": 89999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NHx8bW9iaWxlJTIwcGhvbmV8ZW58MHx8MHx8fDA%3D",
            "rating": 4.5,
            "reviews_count": 420,
            "brand": "Google",
            "stock": 20
        },
        {
            "name": "Xiaomi 14 Ultra",
            "description": "Photography-focused flagship with Leica partnership, 1-inch sensor, and professional camera features.",
            "price": 79999.00,
            "category": "Mobiles",
            "image_url": "https://plus.unsplash.com/premium_photo-1680985551022-ad298e8a5f82?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8Nnx8bW9iaWxlfGVufDB8fDB8fHww",
            "rating": 4.4,
            "reviews_count": 380,
            "brand": "Xiaomi",
            "stock": 35
        },
        {
            "name": "Nothing Phone (2a)",
            "description": "Unique transparent design with Glyph interface, clean Android experience, and great value for money.",
            "price": 29999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1567581935884-3349723552ca?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8OXx8bW9iaWxlfGVufDB8fDB8fHww",
            "rating": 4.3,
            "reviews_count": 280,
            "brand": "Nothing",
            "stock": 40
        },
        {
            "name": "i phone 10x Pro",
            "description": "Camera-centric smartphone with Zeiss optics, 100x digital zoom, and professional photography features.",
            "price": 84999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1616348436168-de43ad0db179?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8OHx8aXBob25lfGVufDB8fDB8fHww",
            "rating": 4.5,
            "reviews_count": 320,
            "brand": "Vivo",
            "stock": 15
        },
        {
            "name": "Oppo Find X7 Ultra",
            "description": "Premium flagship with dual periscope cameras, 100W charging, and premium build quality.",
            "price": 79999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1649859398731-d3c4ebca53fc?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MTN8fG9wcG98ZW58MHx8MHx8fDA%3D",
            "rating": 4.4,
            "reviews_count": 290,
            "brand": "Oppo",
            "stock": 22
        },
        {
            "name": "Realme GT 6",
            "description": "Gaming-focused smartphone with Snapdragon 8s Gen 3, 120W charging, and advanced cooling system.",
            "price": 39999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1723310181273-da4c41f7cb10?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8NXx8cmVhbG1lfGVufDB8fDB8fHww",
            "rating": 4.2,
            "reviews_count": 180,
            "brand": "Realme",
            "stock": 45
        },
        {
            "name": "Motorola Edge 50 Pro",
            "description": "Stock Android experience with clean UI, good camera system, and reliable performance.",
            "price": 34999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1706289764950-a02fb30b53b1?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8OXx8cmVhbG1lfGVufDB8fDB8fHww",
            "rating": 4.1,
            "reviews_count": 150,
            "brand": "Motorola",
            "stock": 30
        },
        {
            "name": "iQOO 12",
            "description": "Gaming smartphone with Snapdragon 8 Gen 3, 120W charging, and advanced gaming features.",
            "price": 49999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1753192698854-fb7f66d929fe?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MTF8fCUyMmlRT098ZW58MHx8MHx8fDA%3D",
            "rating": 4.3,
            "reviews_count": 200,
            "brand": "iQOO",
            "stock": 25
        },
        {
            "name": "Honor Magic 6 Pro",
            "description": "Premium flagship with advanced AI features, excellent camera system, and long-lasting battery.",
            "price": 69999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1616348436168-de43ad0db179?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8OHx8aXBob25lfGVufDB8fDB8fHww",
            "rating": 4.4,
            "reviews_count": 160,
            "brand": "Honor",
            "stock": 18
        },
        {
            "name": "Asus ROG Phone 8",
            "description": "Ultimate gaming smartphone with Snapdragon 8 Gen 3, 165Hz display, and gaming accessories.",
            "price": 89999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8N3x8c2Ftc3VuZ3xlbnwwfHwwfHx8MA%3D%3D",
            "rating": 4.6,
            "reviews_count": 120,
            "brand": "Asus",
            "stock": 12
        },
        {
            "name": "Redmi Note 13 Pro",
            "description": "Value-for-money smartphone with 200MP camera, 67W charging, and premium design.",
            "price": 24999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1725304774412-c0c20ef03689?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MjB8fCUyMlJlZG1pfGVufDB8fDB8fHww",
            "rating": 4.2,
            "reviews_count": 450,
            "brand": "Redmi",
            "stock": 60
        },
        {
            "name": "vivo y75 5g",
            "description": "Camera-focused smartphone with 50MP main camera, AI photography, and stylish design.",
            "price": 19999.00,
            "category": "Mobiles",
            "image_url": "https://images.unsplash.com/photo-1755318535396-cdb062dc60bd?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8dml2byUyMHBob25lfGVufDB8fDB8fHww",
            "rating": 4.0,
            "reviews_count": 180,
            "brand": "Tecno",
            "stock": 40
        },

        # FASHION (15 products)
        {
            "name": "Nike Air Max 270",
            "description": "Comfortable running shoes with Max Air cushioning, breathable mesh upper, and modern design.",
            "price": 12999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 320,
            "brand": "Nike",
            "stock": 25
        },
        {
            "name": "Adidas Ultraboost 22",
            "description": "Premium running shoes with Boost midsole, Primeknit upper, and responsive energy return.",
            "price": 15999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1549298916-b41d501d3772?auto=format&fit=crop&w=400&q=80",
            "rating": 4.6,
            "reviews_count": 280,
            "brand": "Adidas",
            "stock": 20
        },
        {
            "name": "Levi's 501 Original Jeans",
            "description": "Classic straight-fit jeans in authentic denim, perfect for everyday wear and timeless style.",
            "price": 3999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1542272604-787c3835535d?auto=format&fit=crop&w=400&q=80",
            "rating": 4.4,
            "reviews_count": 450,
            "brand": "Levi's",
            "stock": 35
        },
        {
            "name": "Zara Cotton T-Shirt",
            "description": "Soft cotton t-shirt with modern fit, available in multiple colors, perfect for casual wear.",
            "price": 1299.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=400&q=80",
            "rating": 4.2,
            "reviews_count": 180,
            "brand": "Zara",
            "stock": 50
        },
        {
            "name": "H&M Hoodie",
            "description": "Comfortable pullover hoodie with kangaroo pocket, soft fleece lining, and relaxed fit.",
            "price": 2499.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?auto=format&fit=crop&w=400&q=80",
            "rating": 4.3,
            "reviews_count": 220,
            "brand": "H&M",
            "stock": 30
        },
        {
            "name": "Puma Classic Sneakers",
            "description": "Retro-style sneakers with suede and leather upper, rubber outsole, and classic Puma branding.",
            "price": 6999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?auto=format&fit=crop&w=400&q=80",
            "rating": 4.1,
            "reviews_count": 150,
            "brand": "Puma",
            "stock": 40
        },
        {
            "name": "Uniqlo Heattech Long Sleeve",
            "description": "Thermal base layer with Heattech technology, lightweight and warm, perfect for layering.",
            "price": 1999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1503341504253-dff4815485f1?auto=format&fit=crop&w=400&q=80",
            "rating": 4.4,
            "reviews_count": 190,
            "brand": "Uniqlo",
            "stock": 45
        },
        {
            "name": "Gap Denim Jacket",
            "description": "Classic denim jacket with button closure, chest pockets, and timeless American style.",
            "price": 4999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1551028719-00167b16eac5?auto=format&fit=crop&w=400&q=80",
            "rating": 4.3,
            "reviews_count": 160,
            "brand": "Gap",
            "stock": 25
        },
        {
            "name": "Converse Chuck Taylor All Star",
            "description": "Iconic canvas sneakers with rubber toe cap, classic high-top design, and timeless appeal.",
            "price": 4999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1549298916-b41d501d3772?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 380,
            "brand": "Converse",
            "stock": 35
        },
        {
            "name": "Forever 21 Summer Dress",
            "description": "Lightweight floral summer dress with comfortable fit, perfect for casual outings and vacations.",
            "price": 1999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=400&q=80",
            "rating": 4.0,
            "reviews_count": 120,
            "brand": "Forever 21",
            "stock": 30
        },
        {
            "name": "Vans Old Skool",
            "description": "Classic skateboarding shoes with suede and canvas upper, waffle outsole, and side stripe.",
            "price": 5999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1549298916-b41d501d3772?auto=format&fit=crop&w=400&q=80",
            "rating": 4.4,
            "reviews_count": 250,
            "brand": "Vans",
            "stock": 28
        },
        {
            "name": "Tommy Hilfiger Polo Shirt",
            "description": "Classic polo shirt with embroidered logo, pique cotton fabric, and preppy American style.",
            "price": 3999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=400&q=80",
            "rating": 4.3,
            "reviews_count": 140,
            "brand": "Tommy Hilfiger",
            "stock": 22
        },
        {
            "name": "New Balance 990v5",
            "description": "Premium running shoes with ENCAP midsole, pigskin suede upper, and superior comfort.",
            "price": 11999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 200,
            "brand": "New Balance",
            "stock": 18
        },
        {
            "name": "Calvin Klein Underwear Set",
            "description": "Premium cotton underwear set with modern fit, comfortable waistband, and quality construction.",
            "price": 2999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?auto=format&fit=crop&w=400&q=80",
            "rating": 4.2,
            "reviews_count": 90,
            "brand": "Calvin Klein",
            "stock": 40
        },
        {
            "name": "Lacoste Tennis Shirt",
            "description": "Classic tennis shirt with crocodile logo, pique cotton fabric, and French elegance.",
            "price": 4999.00,
            "category": "Fashion",
            "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=400&q=80",
            "rating": 4.4,
            "reviews_count": 110,
            "brand": "Lacoste",
            "stock": 25
        },

        # ELECTRONICS (15 products)
        {
            "name": "MacBook Air M3",
            "description": "Ultra-thin laptop with Apple M3 chip, 13.6-inch Liquid Retina display, and all-day battery life.",
            "price": 99999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=400&q=80",
            "rating": 4.7,
            "reviews_count": 450,
            "brand": "Apple",
            "stock": 20
        },
        {
            "name": "Dell XPS 13",
            "description": "Premium ultrabook with Intel i7 processor, 13.4-inch InfinityEdge display, and premium build quality.",
            "price": 89999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 320,
            "brand": "Dell",
            "stock": 15
        },
        {
            "name": "Sony WH-1000XM5 Headphones",
            "description": "Industry-leading noise-canceling headphones with 30-hour battery life and exceptional sound quality.",
            "price": 29999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=400&q=80",
            "rating": 4.8,
            "reviews_count": 680,
            "brand": "Sony",
            "stock": 30
        },
        {
            "name": "iPad Air 5th Gen",
            "description": "Powerful tablet with M1 chip, 10.9-inch Liquid Retina display, and Apple Pencil support.",
            "price": 49999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?auto=format&fit=crop&w=400&q=80",
            "rating": 4.6,
            "reviews_count": 420,
            "brand": "Apple",
            "stock": 25
        },
        {
            "name": "Samsung 55-inch QLED TV",
            "description": "4K QLED smart TV with Quantum Dot technology, HDR10+, and built-in streaming apps.",
            "price": 79999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 280,
            "brand": "Samsung",
            "stock": 12
        },
        {
            "name": "Nintendo Switch OLED",
            "description": "Gaming console with 7-inch OLED screen, detachable Joy-Con controllers, and portable/tabletop modes.",
            "price": 34999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?auto=format&fit=crop&w=400&q=80",
            "rating": 4.7,
            "reviews_count": 520,
            "brand": "Nintendo",
            "stock": 35
        },
        {
            "name": "Canon EOS R6 Mark II",
            "description": "Professional mirrorless camera with 24.2MP sensor, 4K video recording, and advanced autofocus.",
            "price": 199999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1502920917128-1aa500764cbd?auto=format&fit=crop&w=400&q=80",
            "rating": 4.8,
            "reviews_count": 180,
            "brand": "Canon",
            "stock": 8
        },
        {
            "name": "Bose QuietComfort 45",
            "description": "Premium noise-canceling headphones with 24-hour battery life and world-class comfort.",
            "price": 24999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=400&q=80",
            "rating": 4.6,
            "reviews_count": 350,
            "brand": "Bose",
            "stock": 22
        },
        {
            "name": "Microsoft Surface Pro 9",
            "description": "2-in-1 tablet/laptop with Intel i7 processor, 13-inch PixelSense display, and Surface Pen support.",
            "price": 109999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=400&q=80",
            "rating": 4.4,
            "reviews_count": 200,
            "brand": "Microsoft",
            "stock": 18
        },
        {
            "name": "DJI Mini 3 Pro Drone",
            "description": "Compact drone with 4K camera, 3-axis gimbal, and 34-minute flight time. Perfect for aerial photography.",
            "price": 89999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1473968512647-3e447244af8f?auto=format&fit=crop&w=400&q=80",
            "rating": 4.7,
            "reviews_count": 150,
            "brand": "DJI",
            "stock": 10
        },
        {
            "name": "Apple Watch Series 9",
            "description": "Advanced smartwatch with S9 chip, health monitoring, GPS, and always-on Retina display.",
            "price": 39999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?auto=format&fit=crop&w=400&q=80",
            "rating": 4.6,
            "reviews_count": 480,
            "brand": "Apple",
            "stock": 40
        },
        {
            "name": "Sony PlayStation 5",
            "description": "Next-gen gaming console with 4K gaming, ray tracing, and ultra-fast SSD storage.",
            "price": 49999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1606144042614-b2417e99c4e3?auto=format&fit=crop&w=400&q=80",
            "rating": 4.8,
            "reviews_count": 650,
            "brand": "Sony",
            "stock": 15
        },
        {
            "name": "Logitech MX Master 3S",
            "description": "Premium wireless mouse with 8000 DPI sensor, 70-day battery life, and ergonomic design.",
            "price": 8999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 220,
            "brand": "Logitech",
            "stock": 50
        },
        {
            "name": "JBL Charge 5 Speaker",
            "description": "Portable Bluetooth speaker with 20-hour battery life, waterproof design, and powerful bass.",
            "price": 12999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?auto=format&fit=crop&w=400&q=80",
            "rating": 4.4,
            "reviews_count": 180,
            "brand": "JBL",
            "stock": 35
        },
        {
            "name": "Kindle Paperwhite",
            "description": "E-reader with 6.8-inch glare-free display, adjustable warm light, and weeks of battery life.",
            "price": 12999.00,
            "category": "Electronics",
            "image_url": "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?auto=format&fit=crop&w=400&q=80",
            "rating": 4.5,
            "reviews_count": 320,
            "brand": "Amazon",
            "stock": 25
        },

        # KITCHEN (15 products)
        {
            "name": "Instant Pot Duo 7-in-1",
            "description": "Multi-functional pressure cooker that replaces 7 kitchen appliances. Perfect for quick and healthy meals.",
            "price": 8999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1514517220037-1957fc826f54?w=800&auto=format&fit=crop&q=70",
            "rating": 4.6,
            "reviews_count": 450,
            "brand": "Instant Pot",
            "stock": 30
        },
        {
            "name": "KitchenAid Stand Mixer",
            "description": "Professional stand mixer with 5-quart bowl, multiple attachments, and powerful motor for baking.",
            "price": 24999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=800&auto=format&fit=crop&q=70",
            "rating": 4.8,
            "reviews_count": 380,
            "brand": "KitchenAid",
            "stock": 15
        },
        {
            "name": "Ninja Food Processor",
            "description": "High-speed food processor with 8-cup capacity, multiple blades, and easy-clean design.",
            "price": 6999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1622579785283-9f3d3c4b8e0d?w=800&auto=format&fit=crop&q=70",
            "rating": 4.4,
            "reviews_count": 220,
            "brand": "Ninja",
            "stock": 25
        },
        {
            "name": "Breville Espresso Machine",
            "description": "Professional espresso machine with built-in grinder, milk frother, and precise temperature control.",
            "price": 39999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=800&auto=format&fit=crop&q=70",
            "rating": 4.7,
            "reviews_count": 180,
            "brand": "Breville",
            "stock": 12
        },
        {
            "name": "Cuisinart Air Fryer",
            "description": "Large capacity air fryer with digital controls, multiple cooking functions, and easy-clean basket.",
            "price": 12999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1625962587385-072e26f4ad1f?w=800&auto=format&fit=crop&q=70",
            "rating": 4.5,
            "reviews_count": 320,
            "brand": "Cuisinart",
            "stock": 20
        },
        {
            "name": "Vitamix Blender",
            "description": "High-performance blender with 64-ounce container, variable speed control, and self-cleaning function.",
            "price": 29999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1622578982340-0b0f3d2da52a?w=800&auto=format&fit=crop&q=70",
            "rating": 4.8,
            "reviews_count": 280,
            "brand": "Vitamix",
            "stock": 18
        },
        {
            "name": "Le Creuset Dutch Oven",
            "description": "Premium enameled cast iron Dutch oven, perfect for braising, baking, and slow cooking.",
            "price": 19999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1506368249639-73a05d6f6488?w=800&auto=format&fit=crop&q=70",
            "rating": 4.9,
            "reviews_count": 150,
            "brand": "Le Creuset",
            "stock": 10
        },
        {
            "name": "Hamilton Beach Coffee Maker",
            "description": "Programmable coffee maker with 12-cup capacity, auto-shutoff, and permanent filter.",
            "price": 3999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1512568400610-62da28bc8a13?w=800&auto=format&fit=crop&q=70",
            "rating": 4.3,
            "reviews_count": 200,
            "brand": "Hamilton Beach",
            "stock": 35
        },
        {
            "name": "OXO Good Grips Can Opener",
            "description": "Ergonomic can opener with soft-grip handles, easy-turn knob, and smooth cutting action.",
            "price": 1999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1583337130417-3346a1be7dee?w=800&auto=format&fit=crop&q=70",
            "rating": 4.6,
            "reviews_count": 180,
            "brand": "OXO",
            "stock": 50
        },
        {
            "name": "All-Clad Non-Stick Pan Set",
            "description": "Professional non-stick cookware set with stainless steel base and PFOA-free coating.",
            "price": 14999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1514511011380-7dc5b2a9a6f1?w=800&auto=format&fit=crop&q=70",
            "rating": 4.7,
            "reviews_count": 120,
            "brand": "All-Clad",
            "stock": 15
        },
        {
            "name": "KitchenAid Toaster",
            "description": "4-slice toaster with extra-wide slots, multiple browning levels, and bagel setting.",
            "price": 6999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1545464333-9f4350903d3a?w=800&auto=format&fit=crop&q=70",
            "rating": 4.4,
            "reviews_count": 160,
            "brand": "KitchenAid",
            "stock": 25
        },
        {
            "name": "Ninja Blender with Smoothie Cups",
            "description": "Personal blender with single-serve cups, perfect for smoothies, protein shakes, and on-the-go blending.",
            "price": 4999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1610484826923-4c3a4b5b3d5a?w=800&auto=format&fit=crop&q=70",
            "rating": 4.5,
            "reviews_count": 240,
            "brand": "Ninja",
            "stock": 30
        },
        {
            "name": "Crock-Pot Slow Cooker",
            "description": "6-quart slow cooker with programmable timer, keep-warm function, and removable stoneware insert.",
            "price": 5999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1604908812681-6403c4e8d5a9?w=800&auto=format&fit=crop&q=70",
            "rating": 4.6,
            "reviews_count": 300,
            "brand": "Crock-Pot",
            "stock": 22
        },
        {
            "name": "Microplane Zester",
            "description": "Premium stainless steel zester for citrus, cheese, and chocolate. Sharp, durable, and easy to clean.",
            "price": 1999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1590502593746-86a3b1318dd1?w=800&auto=format&fit=crop&q=70",
            "rating": 4.8,
            "reviews_count": 140,
            "brand": "Microplane",
            "stock": 40
        },
        {
            "name": "Keurig K-Elite Coffee Maker",
            "description": "Single-serve coffee maker with 8 brew sizes, strong brew option, and 75-ounce water reservoir.",
            "price": 8999.00,
            "category": "Kitchen",
            "image_url": "https://images.unsplash.com/photo-1536697246787-1f7ae568d1f0?w=800&auto=format&fit=crop&q=70",
            "rating": 4.4,
            "reviews_count": 190,
            "brand": "Keurig",
            "stock": 18
        }
    ]
    
    db = SessionLocal()
    
    try:
        # Create all products
        for product_data in products_data:
            product = models.Product(**product_data)
            db.add(product)
        
        db.commit()
        print(f"✅ Created {len(products_data)} sample products successfully!")
        
        # Create a sample user if not exists
        existing_user = db.query(models.User).filter(models.User.email == "demo@shopy.com").first()
        if not existing_user:
            sample_user = models.User(
                username="demo_user",
                email="demo@shopy.com",
                password="$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K.8K.8K"  # password: demo123
            )
            db.add(sample_user)
            db.commit()
            print("✅ Created sample user: demo@shopy.com (password: demo123)")
        else:
            print("ℹ️ Sample user already exists; skipping user creation")
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    # Create tables first
    models.Base.metadata.create_all(bind=engine)
    print("✅ Database tables created!")
    
    # Create sample data
    create_sample_products()
