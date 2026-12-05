
import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

WIDTH = 1280
HEIGHT = 720
OUTPUT = "kids_nursery_rhyme.mp4"

scenes = [
    {
        "title": "HELLO LITTLE FRIENDS!",
        "subtitle": "Let's sing and dance today!",
        "color": (255, 190, 220),
        "emoji": "🐻"
    },
    {
        "title": "ONE, TWO, THREE!",
        "subtitle": "Let's count together!",
        "color": (255, 225, 130),
        "emoji": "🐰"
    },
    {
        "title": "RED, YELLOW, BLUE!",
        "subtitle": "Colors are fun to learn!",
        "color": (140, 220, 255),
        "emoji": "🐥"
    },
    {
        "title": "GOODBYE FRIENDS!",
        "subtitle": "See you again! Bye bye!",
        "color": (190, 170, 255),
        "emoji": "🌈"
    }
]

os.makedirs("frames", exist_ok=True)

font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font = ImageFont.truetype(font_path, 65)
small_font = ImageFont.truetype(font_path, 35)

for i, scene in enumerate(scenes):
    img = Image.new("RGB", (WIDTH, HEIGHT), scene["color"])
    draw = ImageDraw.Draw(img)

    draw.ellipse((430, 60, 850, 480), fill="white")

    draw.text(
        (WIDTH // 2, 240),
        scene["emoji"],
        font=ImageFont.truetype(font_path, 150),
        fill="black",
        anchor="mm"
    )

    draw.text(
        (WIDTH // 2, 530),
        scene["title"],
        font=font,
        fill="black",
        anchor="mm"
    )

    draw.text(
        (WIDTH // 2, 625),
        scene["subtitle"],
        font=small_font,
        fill="black",
        anchor="mm"
    )

    img.save(f"frames/scene_{i:03d}.png")

subprocess.run([
    "ffmpeg", "-y",
    "-framerate", "1/3",
    "-i", "frames/scene_%03d.png",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    OUTPUT
], check=True)

print("Nursery rhyme video created:", OUTPUT)
