import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration class for MarkItUp backend"""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'markitup-secret-key-change-in-production')
    DEBUG = os.getenv('DEBUG', 'True') == 'True'
    
    # API Keys
    GEMINI_API_KEY = "AIzaSyD0fpXvRlkZes_d2Zu2tI0-rQiuz-CBQW0"
    API2CART_API_KEY = "a3640d2adc5a6aef7ee2942015d2553b"
    PHOTOROOM_API_KEY = "sandbox_sk_pr_default_b4ddb99549d4d6c401d1a4e28f875ef533421ea3"
    LATEAPI_KEY = "sk_5ddbe8553f76f5d4688be60a637a2b1e5162e5995070b1ebc8c54126ffc55fcb"
    
    # Firebase Configuration
    FIREBASE_CREDENTIALS = os.getenv('FIREBASE_CREDENTIALS', 'firebase-credentials.json')
    
    # CORS Settings
    CORS_ORIGINS = ["*"]  # Allow all origins for development
    
    # File Upload Settings
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'wav', 'mp3', 'm4a', 'webm'}
    
    # API2Cart Configuration
    API2CART_BASE_URL = "https://api.api2cart.com/v1.1"
    
    # PhotoRoom Configuration
    PHOTOROOM_BASE_URL = "https://sdk.photoroom.com/v1"
    
    # Gemini Configuration
    GEMINI_MODEL = "gemini-1.5-flash"
    
    @staticmethod
    def allowed_file(filename):
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS
