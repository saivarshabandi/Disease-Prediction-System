from flask import Flask
from flask_cors import CORS
from routes.predict import predict_bp
from routes.compare import compare_bp

app = Flask(__name__)
CORS(app)

app.register_blueprint(predict_bp, url_prefix='/api')
app.register_blueprint(compare_bp, url_prefix='/api')

@app.route('/api/health')
def health():
    return {'status': 'ok', 'message': 'Disease Prediction API running'}

if __name__ == '__main__':
    app.run(debug=True, port=5000)
