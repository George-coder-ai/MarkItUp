import whisper
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from config import Config
from api.auth import auth_bp
from api.products import products_bp
from api.orders import orders_bp
from api.profile import profile_bp

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
CORS(app, resources={r"/api/*": {"origins": Config.CORS_ORIGINS}})

# Create upload folder if it doesn't exist
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

# Load Whisper model for speech-to-text
print("Loading Whisper model...")
whisper_model = whisper.load_model("base")
print("Whisper model loaded successfully!")

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(products_bp, url_prefix='/api/products')
app.register_blueprint(orders_bp, url_prefix='/api/orders')
app.register_blueprint(profile_bp, url_prefix='/api/profile')

@app.route('/')
def index():
    return jsonify({
        "message": "MarkItUp API Server",
        "version": "1.0.0",
        "status": "running"
    })

@app.route("/api/speech-to-text", methods=["POST"])
def speech_to_text():
    """
    Convert speech audio to text using Whisper
    Accepts audio file and returns transcribed text
    """
    try:
        if 'audio' not in request.files:
            return jsonify({"error": "No audio file provided"}), 400
        
        file = request.files["audio"]
        
        if file.filename == '':
            return jsonify({"error": "Empty filename"}), 400
        
        # Save the uploaded file
        filepath = os.path.join(Config.UPLOAD_FOLDER, "input.wav")
        file.save(filepath)
        
        # Transcribe audio using Whisper
        # Note: Whisper will auto-detect language, but we can specify if needed
        result = whisper_model.transcribe(filepath, language="en")
        
        # Clean up the file
        if os.path.exists(filepath):
            os.remove(filepath)
        
        return jsonify({
            "success": True,
            "text": result["text"],
            "language": result.get("language", "en")
        })
    
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
