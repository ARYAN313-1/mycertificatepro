from flask import Flask, render_template, request, send_from_directory, url_for
from PIL import Image, ImageDraw, ImageFont
import os, uuid, datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        date = datetime.date.today().strftime("%B %d, %Y")
        cert_path, filename = generate_certificate(name, date)
        img_url = url_for('static', filename=f'generated_certificates/{filename}')
        return render_template('preview.html', image_url=img_url, filename=filename)
    return render_template('index.html')

@app.route('/download/<filename>')
def download(filename):
    folder = os.path.join(app.root_path, 'static', 'generated_certificates')
    return send_from_directory(folder, filename, as_attachment=True)

def generate_certificate(name, date):
    template_path = os.path.join(app.root_path, 'static', 'certificate_template.png')
    img = Image.open(template_path)
    draw = ImageDraw.Draw(img)

    # Load font with fallback
    font_path = os.path.join(app.root_path, 'static', 'fonts', 'PoiretOne-Regular.ttf')
    font = ImageFont.truetype(font_path, 48) \
        if os.path.exists(font_path) else ImageFont.load_default()

    # Center name
    w, h = draw.textsize(name, font=font)
    x = (img.width - w) // 2; y = 620
    draw.text((x, y), name, font=font, fill='black')

    # Add date below
    date_font = ImageFont.truetype(font_path, 32) if os.path.exists(font_path) else ImageFont.load_default()
    dw, dh = draw.textsize(date, font=date_font)
    dx = (img.width - dw) // 2; dy = y + 60
    draw.text((dx, dy), date, font=date_font, fill='black')

    # Save
    out_folder = os.path.join(app.root_path, 'static', 'generated_certificates')
    os.makedirs(out_folder, exist_ok=True)
    filename = f"{uuid.uuid4().hex}.png"
    img.save(os.path.join(out_folder, filename))
    return os.path.join(out_folder, filename), filename

if __name__ == '__main__':
    app.run(debug=True, port=5050)

from flask import Flask, render_template, request, send_from_directory, url_for
from PIL import Image, ImageDraw, ImageFont
import os, uuid, datetime

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        date = datetime.date.today().strftime("%B %d, %Y")
        cert_path, filename = generate_certificate(name, date)
        img_url = url_for('static', filename=f'generated_certificates/{filename}')
        return render_template('preview.html', image_url=img_url, filename=filename)
    return render_template('index.html')

@app.route('/download/<filename>')
def download(filename):
    folder = os.path.join(app.root_path, 'static', 'generated_certificates')
    return send_from_directory(folder, filename, as_attachment=True)

def generate_certificate(name, date):
    template_path = os.path.join(app.root_path, 'static', 'certificate_template.png')
    img = Image.open(template_path)
    draw = ImageDraw.Draw(img)

    # Load font with fallback
    font_path = os.path.join(app.root_path, 'static', 'fonts', 'PoiretOne-Regular.ttf')
    font = ImageFont.truetype(font_path, 48) \
        if os.path.exists(font_path) else ImageFont.load_default()

    # Center name
    w, h = draw.textsize(name, font=font)
    x = (img.width - w) // 2; y = 620
    draw.text((x, y), name, font=font, fill='black')

    # Add date below
    date_font = ImageFont.truetype(font_path, 32) if os.path.exists(font_path) else ImageFont.load_default()
    dw, dh = draw.textsize(date, font=date_font)
    dx = (img.width - dw) // 2; dy = y + 60
    draw.text((dx, dy), date, font=date_font, fill='black')

    # Save
    out_folder = os.path.join(app.root_path, 'static', 'generated_certificates')
    os.makedirs(out_folder, exist_ok=True)
    filename = f"{uuid.uuid4().hex}.png"
    img.save(os.path.join(out_folder, filename))
    return os.path.join(out_folder, filename), filename

if __name__ == '__main__':
    app.run(debug=True, port=5050)
