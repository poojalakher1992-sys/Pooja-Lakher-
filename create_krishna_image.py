from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

# Create image with Mahabharata-inspired background
width, height = 1280, 720
image = Image.new('RGB', (width, height), color=(20, 15, 35))  # Dark purple/blue base

# Create a gradient-like effect for epic battlefield atmosphere
draw = ImageDraw.Draw(image, 'RGBA')

# Add layered background colors - Mahabharata battlefield theme
# Top: Golden sky
for y in range(150):
    color_value = int(255 - (y / 150) * 100)
    draw.line([(0, y), (width, y)], fill=(255, 200, 100, 255))

# Middle: Orange/red sunset (battle scene)
for y in range(150, 400):
    ratio = (y - 150) / 250
    r = int(255 - ratio * 50)
    g = int(140 - ratio * 40)
    b = int(100 - ratio * 80)
    draw.line([(0, y), (width, y)], fill=(r, g, b, 255))

# Bottom: Dark ground
for y in range(400, height):
    draw.line([(0, y), (width, y)], fill=(30, 20, 40, 255))

# Add some texture/pattern for dramatic effect
for i in range(0, width, 40):
    for j in range(0, height, 40):
        draw.ellipse([i, j, i+20, j+20], fill=(255, 200, 100, 30))

# Add text with motivational Krishna message
try:
    # Try to use a bold font, fallback to default
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
    quote_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
    name_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf", 35)
except:
    title_font = ImageFont.load_default()
    quote_font = ImageFont.load_default()
    name_font = ImageFont.load_default()

# Draw Krishna name in large golden text
krishna_text = "KRISHNA"
bbox = draw.textbbox((0, 0), krishna_text, font=title_font)
text_width = bbox[2] - bbox[0]
x_pos = (width - text_width) // 2
draw.text((x_pos + 2, 150 + 2), krishna_text, fill=(0, 0, 0, 180), font=title_font)
draw.text((x_pos, 150), krishna_text, fill=(255, 215, 0, 255), font=title_font)

# Draw motivational quote
quote = "Perform your duty without attachment"
quote_bbox = draw.textbbox((0, 0), quote, font=quote_font)
quote_width = quote_bbox[2] - quote_bbox[0]
quote_x = (width - quote_width) // 2
draw.text((quote_x + 1, 320 + 1), quote, fill=(0, 0, 0, 150), font=quote_font)
draw.text((quote_x, 320), quote, fill=(255, 255, 255, 255), font=quote_font)

# Draw second line of quote
quote2 = "Victory shall be yours"
quote2_bbox = draw.textbbox((0, 0), quote2, font=quote_font)
quote2_width = quote2_bbox[2] - quote2_bbox[0]
quote2_x = (width - quote2_width) // 2
draw.text((quote2_x + 1, 390 + 1), quote2, fill=(0, 0, 0, 150), font=quote_font)
draw.text((quote2_x, 390), quote2, fill=(255, 200, 100, 255), font=quote_font)

# Draw "Bhagavad Gita" attribution
attribution = "~ Bhagavad Gita"
attr_bbox = draw.textbbox((0, 0), attribution, font=name_font)
attr_width = attr_bbox[2] - attr_bbox[0]
attr_x = (width - attr_width) // 2
draw.text((attr_x, 480), attribution, fill=(200, 170, 120, 255), font=name_font)

# Add decorative elements (stars/sparkles)
for i in range(15):
    import random
    x = random.randint(0, width)
    y = random.randint(50, 200)
    draw.ellipse([x, y, x+5, y+5], fill=(255, 255, 150, 200))
    draw.ellipse([x-1, y-1, x+6, y+6], fill=(255, 220, 100, 100))

# Save the image
output_path = 'krishna_motivational_1280x720.png'
image.save(output_path, 'PNG')
print(f"Image created successfully: {output_path}")
print(f"Dimensions: {width}x{height}")
