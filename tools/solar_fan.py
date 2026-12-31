"""Draw the solar disk and characteristic rays of the RMO mark."""

from pathlib import Path
import hashlib
import io
import math
from PIL import Image, ImageDraw, ImageFont


def render():
    scale = 4
    image = Image.new("RGBA", (2145 * scale, 733 * scale))
    pen = ImageDraw.Draw(image)
    ink = "#123849"
    teal = "#117777"

    def coords(*v):
        return tuple(round(x * scale) for x in v)

    def disk(x, y, radius, color):
        pen.ellipse(coords(x - radius, y - radius, x + radius, y + radius), fill=color)

    def ray(x, y, r, angle):
        return (x + r * math.cos(angle), y - r * math.sin(angle))

    for i in range(24):
        a = i * math.pi / 12
        pen.line(
            coords(*ray(325, 340, 235, a), *ray(325, 340, 270 if i % 2 else 290, a)),
            fill="#e88627",
            width=14 * scale,
        )
    disk(325, 340, 201, "#ed8424")
    disk(312, 319, 173, "#ffb733")
    disk(266, 280, 88, "#ffcd55")
    origin = (549, 644)
    for i, color in enumerate([ink, teal, "#269993", "#62b8ad", "#97d5c8", "#c2e8de"]):
        a = math.radians(159 - 23 * i)
        pts = [origin] + [ray(*origin, 424, a - math.radians(t)) for t in range(22)]
        pen.polygon([coords(*pt) for pt in pts], fill=color)
    disk(*origin, 28, ink)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 403 * scale)
    pen.text(coords(1020, 375), "RMO", fill=ink, font=font, anchor="lm")
    return image.resize((2145, 733), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    data = io.BytesIO()
    render().save(data, format="PNG")
    content = data.getvalue()
    path = (
        Path(__file__).resolve().parents[1]
        / "public/assets"
        / (hashlib.sha256(content).hexdigest() + ".png")
    )
    path.write_bytes(content)
    print(path.name)
