from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate():
    data = request.json

    translated = GoogleTranslator(
        source=data['source'],
        target=data['target']
    ).translate(data['text'])

    return jsonify({
        "translated_text": translated
    })

if __name__ == '__main__':
    app.run(debug=True)