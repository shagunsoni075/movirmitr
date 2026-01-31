import os
from PIL import Image, ImageDraw

# Movie mappings - based on what exists in static/img
movies_config = [
    {
        "title": "Inception",
        "poster": "img/inception.png",
        "banner": "img/banners/inception_banner.png",
        "color_bg": "#0a0a0a",
        "color_accent": "#00ff00"
    },
    {
        "title": "The Dark Knight",
        "poster": "img/darkknight.png",
        "banner": "img/banners/darkknight_banner.png",
        "color_bg": "#1a1a1a",
        "color_accent": "#ffcc00"
    },
    {
        "title": "Dune",
        "poster": "img/dune.png",
        "banner": "img/banners/dune_banner.png",
        "color_bg": "#3d2817",
        "color_accent": "#d4af37"
    },
    {
        "title": "3 Idiots",
        "poster": "img/3idiots.png",
        "banner": "img/banners/3idiots_banner.png",
        "color_bg": "#2a5f3f",
        "color_accent": "#ff6600"
    },
    {
        "title": "RRR",
        "poster": "img/rrr.png",
        "banner": "img/banners/rrr_banner.png",
        "color_bg": "#1a1a2e",
        "color_accent": "#e50914"
    },
    {
        "title": "Lagaan",
        "poster": "img/lagaan.png",
        "banner": "img/banners/lagaan_banner.png",
        "color_bg": "#4a3728",
        "color_accent": "#ffd700"
    },
    {
        "title": "Oppenheimer",
        "poster": "img/oppenheimer.png",
        "banner": "img/banners/oppenheimer_banner.png",
        "color_bg": "#2a2a2a",
        "color_accent": "#ffd700"
    },
    {
        "title": "Killers of the Flower Moon",
        "poster": "img/killer.png",
        "banner": "img/banners/killer_banner.png",
        "color_bg": "#1a0a0a",
        "color_accent": "#8b4513"
    },
    {
        "title": "Poor Things",
        "poster": "img/poorthings.png",
        "banner": "img/banners/poorthings_banner.png",
        "color_bg": "#1a1a1a",
        "color_accent": "#87ceeb"
    },
    {
        "title": "Barbie",
        "poster": "img/barbie.png",
        "banner": "img/banners/barbie_banner.png",
        "color_bg": "#ff1493",
        "color_accent": "#ffffff"
    },
    {
        "title": "The Brutalist",
        "poster": "img/brutalist.png",
        "banner": "img/banners/brutalist_banner.png",
        "color_bg": "#3a3a3a",
        "color_accent": "#daa520"
    },
    {
        "title": "Aavesham",
        "poster": "img/aavesham.png",
        "banner": "img/banners/aavesham_banner.png",
        "color_bg": "#1a1a1a",
        "color_accent": "#ff6347"
    },
]

# Create banners folder if it doesn't exist
banners_path = r"static\img\banners"
os.makedirs(banners_path, exist_ok=True)

# Create missing banner images
print("Creating banner images...")
for movie in movies_config:
    banner_path = movie["banner"].replace("img/", "static/img/")
    
    if os.path.exists(banner_path):
        print(f"Skipped (exists): {os.path.basename(banner_path)}")
        continue
    
    # Create 1200x400 banner image
    img = Image.new('RGB', (1200, 400), color=movie["color_bg"])
    draw = ImageDraw.Draw(img)
    
    # Draw accent bar at top
    draw.rectangle([0, 0, 1200, 80], fill=movie["color_accent"])
    
    # Draw title text in center
    draw.text((600, 200), movie["title"], fill='#ffffff', anchor="mm")
    
    img.save(banner_path)
    print(f"Created: {os.path.basename(banner_path)}")

# Check and create missing poster images
print("\nChecking poster images...")
poster_files = [movie["poster"].replace("img/", "static/img/") for movie in movies_config]
for poster_path in poster_files:
    if os.path.exists(poster_path):
        print(f"Exists: {os.path.basename(poster_path)}")
    else:
        print(f"Missing: {os.path.basename(poster_path)} - Creating...")
        # Create 200x300 poster
        img = Image.new('RGB', (200, 300), color='#1a1a1a')
        draw = ImageDraw.Draw(img)
        draw.rectangle([0, 0, 200, 80], fill='#e50914')
        img.save(poster_path)
        print(f"Created: {os.path.basename(poster_path)}")

print("\nAll banner and poster images processed successfully!")
