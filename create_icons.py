from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size):
    # Create image with gradient background
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    # Draw gradient background
    for y in range(size):
        r = int(102 + (118 - 102) * y / size)
        g = int(126 + (75 - 126) * y / size)
        b = int(234 + (162 - 234) * y / size)
        draw.rectangle([(0, y), (size, y+1)], fill=(r, g, b))
    
    # Draw circle background
    circle_margin = size // 6
    draw.ellipse(
        [(circle_margin, circle_margin), (size - circle_margin, size - circle_margin)],
        fill='white',
        outline=None
    )
    
    # Draw PUT text
    try:
        font_size = size // 3
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
    except:
        font = ImageFont.load_default()
    
    text = "PUT"
    
    # Get text bounding box
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Center text
    x = (size - text_width) // 2
    y = (size - text_height) // 2 - size // 20
    
    # Draw text
    draw.text((x, y), text, fill='#667eea', font=font)
    
    # Draw small dollar sign
    try:
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size // 3)
    except:
        small_font = ImageFont.load_default()
    
    dollar_text = "$"
    bbox = draw.textbbox((0, 0), dollar_text, font=small_font)
    dollar_width = bbox[2] - bbox[0]
    
    dollar_x = size // 2 - dollar_width // 2
    dollar_y = y + text_height + size // 20
    
    draw.text((dollar_x, dollar_y), dollar_text, fill='#764ba2', font=small_font)
    
    return img

# Create icons
icon_192 = create_icon(192)
icon_512 = create_icon(512)

# Save icons
icon_192.save('icon-192.png')
icon_512.save('icon-512.png')

print("Iconos creados exitosamente!")
