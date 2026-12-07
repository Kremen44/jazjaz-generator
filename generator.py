import os
import io
import base64
from flask import Flask, request, render_template_string
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps

app = Flask(__name__)

HTML = """
<!doctype html>
<html>
<head><title>Generator hahajev</title></head>
<body style="font-family: sans-serif; max-width: 600px; margin: 40px auto; text-align: center;">
    <h2>Jaz jaz Generator</h2>
    <p style="color: red; font-weight: bold;">Jasna označitev, da aplikacija teče v Docker kontejnerju </br> hostname: {{ hostname }}</p>
    <form method="post" enctype="multipart/form-data">
        <p><input type="file" name="image" accept="image/*" required></p>
        <p><input type="text" name="top_text" placeholder="Zgornji tekst" style="width: 80%; padding: 8px;"></p>
        <p><input type="text" name="bottom_text" placeholder="Spodnji tekst" style="width: 80%; padding: 8px;"></p>
        <p>
            <label style="cursor: pointer; margin-right: 15px;" title="spremeni barve">
                <input type="checkbox" name="deep_fry"> Začini sliko
            </label>
            <label style="cursor: pointer;" title="podvoji širino">
                <input type="checkbox" name="stretch"> Razširi
            </label>
        </p>
        <p><button type="submit" style="padding: 10px 20px; cursor: pointer;">Generiraj Jaz jaz</button></p>
    </form>
    {% if meme_data %}
        <hr>
        <h3>Tvoj Jaz jaz:</h3>

        <img src="data:image/png;base64,{{ meme_data }}"
             style="max-width: 100%; border: 2px solid black;">

        <p>
            <a href="data:image/png;base64,{{ meme_data }}"
               download="{{ download_name }}">
                <button type="button" style="padding: 10px 20px; cursor: pointer;">
                    Shrani Jaz jaz
                </button>
            </a>
        </p>
    {% endif %}
</body>
</html>
"""

def draw_text(draw, text, y_pos, img_width, font):
    text = text.upper()
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    x = (img_width - text_w) / 2

    # Črna obroba
    for dx in [-2, 2]:
        for dy in [-2, 2]:
            draw.text((x + dx, y_pos + dy), text, font=font, fill="black")
    draw.text((x, y_pos), text, font=font, fill="white")

@app.route("/", methods=["GET", "POST"])
def index():
    meme_data = None
    hostname = os.uname()[1]
    download_name = "meme_jazjaz.png"

    if request.method == "POST":
        file = request.files["image"]
        top_text = request.form.get("top_text", "")
        bottom_text = request.form.get("bottom_text", "")
        deep_fry_enabled = request.form.get("deep_fry")
        stretch_enabled = request.form.get("stretch")

        # Ime (filename_jazjaz.png)
        orig_filename = os.path.splitext(file.filename)[0]
        if orig_filename:
            download_name = f"{orig_filename}_jazjaz.png"

        # Odpiranje slike (Pillow)
        img = Image.open(file.stream).convert("RGB")

        # Obravanje
        if deep_fry_enabled:
            img = ImageEnhance.Contrast(img).enhance(2.5)
            img = ImageEnhance.Color(img).enhance(3.5)
            img = ImageOps.posterize(img, 4)

        # Razstegovanje
        if stretch_enabled:
            new_width = img.width * 2
            new_height = img.height
            img = img.resize((new_width, new_height))

        # Ozadje
        draw = ImageDraw.Draw(img)
        
        # Pisava
        font_size = max(20, int(img.width / 12))
        try:
            font = ImageFont.truetype("impact.ttf", font_size)
        except:
            font = ImageFont.load_default()

        # Text
        if top_text:
            draw_text(draw, top_text, 15, img.width, font)
        if bottom_text:
            draw_text(draw, bottom_text, img.height - font_size - 25, img.width, font)

        # Kodiranje za html
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        meme_data = base64.b64encode(buf.getvalue()).decode("utf-8")

    return render_template_string(HTML, meme_data=meme_data, download_name=download_name, hostname=hostname)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)