from flask import Blueprint, request, jsonify
import firebase_admin
from firebase_admin import credentials, auth, firestore
import os

auth_bp = Blueprint('auth', __name__)

# Initialize Firebase Admin (only once)
try:
    if not firebase_admin._apps:
        # For MVP, we'll use a simple initialization
        # In production, use actual Firebase credentials
        cred = credentials.Certificate('firebase-credentials.json') if os.path.exists('firebase-credentials.json') else None
        if cred:
            firebase_admin.initialize_app(cred)
            db = firestore.client()
        else:
            # Fallback for MVP without Firebase credentials
            db = None
            print("Warning: Firebase credentials not found. Using mock authentication.")
except Exception as e:
    db = None
    print(f"Firebase initialization error: {e}")

# Mock user storage for MVP (replace with Firebase in production)
mock_users = {}

@auth_bp.route('/signup', methods=['POST'])
def signup():
    """
    Register a new seller
    
    Required fields:
    - seller_name
    - shop_name
    - email
    - password
    - phone
    - address
    - location (GPS)
    - category (clothing/jewellery)
    - marketplace_credentials (optional)
    - social_media_credentials (optional)
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['seller_name', 'shop_name', 'email', 'password', 'phone', 'address', 'category']
        for field in required_fields:
            if field not in data:
                return jsonify({"success": False, "error": f"Missing required field: {field}"}), 400
        
        email = data['email']
        
        # Check if user already exists
        if email in mock_users:
            return jsonify({"success": False, "error": "User already exists"}), 400
        
        # Create user in Firebase (or mock storage for MVP)
        if db:
            try:
                # Create Firebase user
                user = auth.create_user(
                    email=email,
                    password=data['password']
                )
                
                # Store additional user data in Firestore
                user_data = {
                    'seller_name': data['seller_name'],
                    'shop_name': data['shop_name'],
                    'email': email,
                    'phone': data['phone'],
                    'address': data['address'],
                    'location': data.get('location', {}),
                    'category': data['category'],
                    'marketplace_credentials': data.get('marketplace_credentials', {}),
                    'social_media_credentials': data.get('social_media_credentials', {}),
                    'created_at': firestore.SERVER_TIMESTAMP
                }
                
                db.collection('sellers').document(user.uid).set(user_data)
                
                return jsonify({
                    "success": True,
                    "user_id": user.uid,
                    "message": "Seller registered successfully"
                })
            except Exception as e:
                return jsonify({"success": False, "error": f"Firebase error: {str(e)}"}), 500
        else:
            # Mock registration for MVP
            user_id = f"user_{len(mock_users) + 1}"
            mock_users[email] = {
                'user_id': user_id,
                'seller_name': data['seller_name'],
                'shop_name': data['shop_name'],
                'email': email,
                'password': data['password'],  # In production, hash this!
                'phone': data['phone'],
                'address': data['address'],
                'location': data.get('location', {}),
                'category': data['category'],
                'marketplace_credentials': data.get('marketplace_credentials', {}),
                'social_media_credentials': data.get('social_media_credentials', {})
            }
            
            return jsonify({
                "success": True,
                "user_id": user_id,
                "message": "Seller registered successfully (Mock)"
            })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login seller
    
    Required fields:
    - email
    - password
    """
    try:
        data = request.get_json()
        
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({"success": False, "error": "Email and password required"}), 400
        
        # Mock login for MVP
        if email in mock_users:
            user = mock_users[email]
            if user['password'] == password:
                return jsonify({
                    "success": True,
                    "user_id": user['user_id'],
                    "seller_name": user['seller_name'],
                    "shop_name": user['shop_name'],
                    "token": f"mock_token_{user['user_id']}",  # In production, use Firebase token
                    "message": "Login successful"
                })
            else:
                return jsonify({"success": False, "error": "Invalid password"}), 401
        else:
            return jsonify({"success": False, "error": "User not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@auth_bp.route('/verify', methods=['POST'])
def verify_token():
    """
    Verify authentication token
    """
    try:
        data = request.get_json()
        token = data.get('token')
        
        if not token:
            return jsonify({"success": False, "error": "Token required"}), 400
        
        # Mock verification for MVP
        if token.startswith('mock_token_'):
            return jsonify({
                "success": True,
                "message": "Token valid"
            })
        else:
            return jsonify({"success": False, "error": "Invalid token"}), 401
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@auth_bp.route('/marketplace-permission', methods=['POST'])
def marketplace_permission():
    """
    Store marketplace permission from seller
    
    Required fields:
    - user_id
    - shop_name
    - phone
    - email
    - marketplaces (array of marketplace details)
    - permission_granted (boolean)
    """
    try:
        data = request.get_json()
        
        # Store permission in database
        permission_data = {
            'user_id': data.get('user_id'),
            'shop_name': data.get('shop_name'),
            'phone': data.get('phone'),
            'email': data.get('email'),
            'marketplaces': data.get('marketplaces', []),
            'permission_granted': data.get('permission_granted', False),
            'timestamp': firestore.SERVER_TIMESTAMP if db else None
        }
        
        if db:
            db.collection('marketplace_permissions').add(permission_data)
        
        return jsonify({
            "success": True,
            "message": "Permission recorded successfully"
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
