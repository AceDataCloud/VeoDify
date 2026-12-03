"""Draw an original identification graphic, not an official Google logo.

This optional artwork script uses Pillow and the standard macOS Arial fonts.
The generated PNG is committed so plugin installation does not require either.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

scale = 4
image = Image.new("RGBA", (400 * scale, 400 * scale), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)
draw.rounded_rectangle(
    (8 * scale, 8 * scale, 392 * scale, 392 * scale), radius=76 * scale, fill="#17283d"
)
draw.ellipse((154 * scale, 57 * scale, 246 * scale, 149 * scale), fill="#50c4b8")
draw.polygon(
    [(188 * scale, 82 * scale), (188 * scale, 124 * scale), (220 * scale, 103 * scale)],
    fill="#17283d",
)
font_dir = Path("/System/Library/Fonts/Supplemental")
title = ImageFont.truetype(str(font_dir / "Arial Bold.ttf"), 105 * scale)
caption = ImageFont.truetype(str(font_dir / "Arial.ttf"), 17 * scale)
draw.text((200 * scale, 222 * scale), "Veo", fill="#ffffff", font=title, anchor="mm")
draw.text(
    (200 * scale, 315 * scale), "ACE DATA CLOUD TOOL", fill="#b7d4d7", font=caption, anchor="mm"
)
image.resize((400, 400), Image.Resampling.LANCZOS).save(
    Path(__file__).resolve().parents[1] / "_assets/icon.png"
)
