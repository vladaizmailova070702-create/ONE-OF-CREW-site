from PIL import Image, ImageDraw, ImageOps

from render_recruitment_posters import INK, RED, ROOT, S, WHITE, logo, text


OUT = ROOT / "assets/originals/direction-covers/2026-12-02"
WEB = ROOT / "assets/web/direction-covers"
SIZE = 1080

COVERS = (
    ("kpop-12", "K-POP 12+", "Cover dance", "k-pop.webp", 0.5),
    ("eclipse-10", "ЭКЛИПС 10+", "Современная хореография", "contemporary.webp", 0.76),
    ("lady-style-25", "LADY STYLE 25+", "Женская хореография", "lady-style.webp", 0.58),
)


def render_cover(slug, title, subtitle, photo_name, center_y):
    canvas = Image.new("RGBA", (SIZE * S, SIZE * S), INK)
    source = WEB.parent / photo_name
    with Image.open(source) as photo:
        crop = ImageOps.fit(photo.convert("L"), (SIZE * S, 600 * S), centering=(0.5, center_y))
        canvas.alpha_composite(crop.convert("RGBA"), (0, 140 * S))
        print(f"{source.name}: {photo.width}x{photo.height}, {source.stat().st_size} bytes")
    draw = ImageDraw.Draw(canvas)
    draw.polygon([(870*S, 0), (915*S, 0), (SIZE*S, 195*S), (SIZE*S, 260*S)], fill=RED)
    logo(canvas, 58, 40, 280)
    draw.rectangle((58*S, 782*S, 72*S, 1024*S), fill=RED)
    text(draw, title, 100, 780, 132, WHITE, "impact.ttf", SIZE - 160)
    text(draw, subtitle, 103, 932, 39, WHITE, max_width=SIZE - 160)
    text(draw, "Хабаровск · Комсомольская, 78", 103, 991, 28, "#D9D9D9", "arial.ttf")
    cover = canvas.convert("RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)
    jpg = OUT / f"{slug}.jpg"
    webp = WEB / f"{slug}-20261202.webp"
    cover.save(jpg, quality=94, optimize=True)
    cover.thumbnail((800, 800), Image.Resampling.LANCZOS)
    cover.save(webp, "WEBP", quality=85, method=6)
    print(f"{slug}: {jpg.stat().st_size} -> {webp.stat().st_size} bytes")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for cover_info in COVERS:
        render_cover(*cover_info)
