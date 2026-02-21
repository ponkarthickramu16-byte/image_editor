# ⚡ PixelForge — Basic Image Editor with Filters

A full-stack image editor built with **Python Flask** (backend) + **HTML/CSS/JS** (frontend).

---

## 📁 Project Structure

```
image_editor/
├── app.py                   # Flask backend
├── requirements.txt         # Python dependencies
├── templates/
│   └── index.html           # Frontend (HTML + CSS + JS)
└── static/
    ├── uploads/             # Uploaded images (auto-created)
    └── processed/           # Processed images (auto-created)
```

---

## 🚀 Setup & Run

### 1. Install Python (3.9+ recommended)
Make sure Python is installed: `python --version`

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the App
```bash
python app.py
```

### 4. Open in Browser
Visit: **http://localhost:5000**

---

## 🎨 Features

### Filters
| Filter | Description |
|---|---|
| Grayscale | Converts image to black & white |
| Sepia | Warm brownish vintage tone |
| Invert | Inverts all pixel colors |
| Edge Detect | Highlights edges in the image |
| Emboss | 3D emboss/relief effect |
| Vignette | Dark border fade effect |
| Warm | Adds warm orange/red tones |
| Cool | Adds cool blue tones |

### Adjustments (Sliders)
- **Brightness** — Make image brighter or darker
- **Contrast** — Increase or decrease contrast
- **Saturation** — Control color intensity
- **Blur** — Gaussian blur with adjustable radius
- **Sharpen** — Enhance image sharpness

### Transformations
- Flip Horizontal / Vertical
- Rotate 90° / 180° / 270°
- Resize (custom width & height)
- Crop (custom left, top, right, bottom)

### Other Features
- Drag & Drop image upload
- Edit history panel
- Download processed image as PNG
- Reset to original at any time
- Keyboard shortcuts: `Ctrl+S` (save), `Ctrl+O` (open), `Ctrl+Z` (reset)

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask |
| Image Processing | Pillow (PIL), NumPy |
| Frontend | HTML5, CSS3, Vanilla JS |
| Fonts | Syne, Space Mono (Google Fonts) |

---

## 📌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Serve the frontend |
| POST | `/upload` | Upload image, returns base64 |
| POST | `/apply_filter` | Apply filter/adjustment |
| POST | `/download` | Return image for download |

---

## 💡 Notes
- Max file size: 16MB
- Supported formats: PNG, JPG, JPEG, GIF, BMP, WebP
- The app runs in debug mode on port 5000 by default
- For production, set `debug=False` and use a WSGI server like Gunicorn
