from flask import Flask, jsonify
from dealers.sentiment import analyze_sentiment

app = Flask(__name__)

@app.get('/health')
def health():
    return jsonify(status='ok')

@app.get('/analyze/<path:text>')
def analyze(text):
    try:
        return jsonify(analyze_sentiment(text))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
