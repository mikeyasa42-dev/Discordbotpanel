from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# ================== CONFIG ==================
BOT_API_URL = 'http://peach.fps.ms:10594/bot_api'  # URL publique de ton bot Discord
SECRET_KEY = 'BestGenCoGen'  # Clé secrète pour sécuriser les requêtes

# ================== ROUTES ==================
@app.route('/')
def home():
    # Page principale avec toutes les commandes stylées
    return render_template('index.html')

@app.route('/api/<action>', methods=['POST'])
def bot_action(action):
    data = request.json
    if not data or data.get('secret') != SECRET_KEY:
        return jsonify({'status': 'error', 'message': 'Unauthorized'}), 403

    payload = {'action': action, 'data': data.get('data', {})}
    try:
        # Envoi la commande au bot Discord
        response = requests.post(BOT_API_URL, json=payload, timeout=10)
        return jsonify(response.json())
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

# ================== RUN ==================
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
