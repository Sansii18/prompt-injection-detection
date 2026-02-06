from flask import Flask, request, jsonify, send_from_directory
from src.pipeline.detector import PromptDetector

app = Flask(__name__)

# instantiate detector (will look in models/)
detector = PromptDetector(model_dir='models')


@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


@app.route('/detect', methods=['POST'])
def detect():
    data = request.get_json(force=True)
    prompt = data.get('prompt') if data else None
    if not prompt:
        return jsonify({'error': 'prompt is required'}), 400
    try:
        res = detector.predict(prompt)
        is_safe = res['prediction'] == 'SAFE'
        return jsonify({'prediction': res['prediction'], 'confidence': res['confidence'], 'is_safe': is_safe})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/', methods=['GET'])
def index():
    # serve a simple demo HTML if present
    try:
        return send_from_directory('static', 'demo.html')
    except Exception:
        return jsonify({'status': 'ok', 'message': 'API running. Use POST /detect to submit prompts.'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
