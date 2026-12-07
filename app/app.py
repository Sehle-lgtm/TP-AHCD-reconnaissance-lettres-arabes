"""Application locale : reconnaissance de lettres arabes manuscrites (AHCD).
Lancer :  python app.py   puis ouvrir http://127.0.0.1:5000
"""
import os
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from keras.models import load_model

ICI = os.path.dirname(os.path.abspath(__file__))
model = load_model(os.path.join(ICI, 'ahcd_model.keras'))

LETTRES = ['ا', 'ب', 'ت', 'ث', 'ج', 'ح', 'خ', 'د', 'ذ', 'ر', 'ز', 'س', 'ش', 'ص',
           'ض', 'ط', 'ظ', 'ع', 'غ', 'ف', 'ق', 'ك', 'ل', 'م', 'ن', 'ه', 'و', 'ي']

app = Flask(__name__)


@app.get('/')
def index():
    return send_from_directory(ICI, 'index.html')


@app.post('/predict')
def predict():
    images = request.get_json()['images']          # [{name, matrix (32x32, 0..255)}]
    X = np.array([img['matrix'] for img in images], dtype='float32')
    # même prétraitement que le dataset : lettre blanche sur fond noir, valeurs dans [0, 1]
    for i in range(len(X)):
        if X[i].mean() > 127:                      # image dessinée en noir sur blanc -> inverser
            X[i] = 255 - X[i]
    X = X / 255.0
    probas = model.predict(X[..., np.newaxis], verbose=0)   # forme (n, 32, 32, 1)
    resultats = []
    for img, p in zip(images, probas):
        k = int(np.argmax(p))
        resultats.append({'name': img['name'], 'label': k + 1,
                          'lettre': LETTRES[k], 'confiance': round(float(p[k]) * 100, 1)})
    return jsonify(resultats)


if __name__ == '__main__':
    app.run(debug=False)
