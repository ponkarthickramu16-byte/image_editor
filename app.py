from flask import Flask, render_template, request, Response, jsonify
import requests
import io

app = Flask(__name__)

# ── remove.bg API key ────────────────────────────────────────────────────────
REMOVE_BG_API_KEY = "XLivQpwLiyzPMyu5XBcHD3e8"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/remove-bg', methods=['POST'])
def remove_bg():
    """Proxy to remove.bg API — API key stored securely on server."""
    try:
        image_file = request.files.get('image_file')
        if not image_file:
            return jsonify({'error': 'No image provided'}), 400

        img_bytes = image_file.read()

        # Resize large images before sending to avoid timeout (keep under 1500px)
        try:
            from PIL import Image
            import io as _io
            img = Image.open(_io.BytesIO(img_bytes))
            max_dim = 1500
            if max(img.size) > max_dim:
                ratio = max_dim / max(img.size)
                new_size = (int(img.width * ratio), int(img.height * ratio))
                img = img.resize(new_size, Image.LANCZOS)
                buf = _io.BytesIO()
                img.save(buf, format='PNG')
                img_bytes = buf.getvalue()
        except ImportError:
            pass  # Pillow not installed — send as-is

        resp = requests.post(
            'https://api.remove.bg/v1.0/removebg',
            headers={'X-Api-Key': REMOVE_BG_API_KEY},
            files={'image_file': ('image.png', img_bytes, 'image/png')},
            data={'size': 'auto'},
            timeout=120
        )

        if not resp.ok:
            try:
                err = resp.json()
                msg = err.get('errors', [{}])[0].get('title', f'remove.bg error {resp.status_code}')
            except Exception:
                msg = f'remove.bg error {resp.status_code}'
            return jsonify({'error': msg}), resp.status_code

        return Response(
            resp.content,
            status=200,
            mimetype='image/png',
            headers={'Content-Disposition': 'inline; filename="removed.png"'}
        )

    except requests.exceptions.ConnectionError:
        return jsonify({'error': 'Cannot reach remove.bg — check internet connection'}), 503
    except requests.exceptions.Timeout:
        return jsonify({'error': 'remove.bg timed out — try a smaller image'}), 504
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("\n✅ PixelForge running!")
    print("👉 Open: http://localhost:5000\n")
    app.run(debug=True, port=5000)