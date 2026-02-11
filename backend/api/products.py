from flask import Blueprint, request, jsonify
import os
from werkzeug.utils import secure_filename
from config import Config
from services.photoroom import PhotoRoomService
from services.gemini import GeminiService
from services.api2cart import API2CartService

products_bp = Blueprint('products', __name__)

# Initialize services
photoroom = PhotoRoomService()
gemini = GeminiService()
api2cart = API2CartService()

# Mock product storage for MVP
mock_products = []

@products_bp.route('/upload-image', methods=['POST'])
def upload_image():
    """
    Upload product image and remove background using PhotoRoom
    """
    try:
        if 'image' not in request.files:
            return jsonify({"success": False, "error": "No image file provided"}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({"success": False, "error": "Empty filename"}), 400
        
        if file and Config.allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
            file.save(filepath)
            
            # Remove background using PhotoRoom
            result = photoroom.remove_background(filepath)
            
            if result.get("success"):
                return jsonify({
                    "success": True,
                    "original_image": filepath,
                    "processed_image": result.get("processed_image_path"),
                    "message": "Image processed successfully"
                })
            else:
                # Return original image if PhotoRoom fails
                return jsonify({
                    "success": True,
                    "original_image": filepath,
                    "processed_image": filepath,
                    "message": "Image uploaded (background removal failed)",
                    "warning": result.get("error")
                })
        else:
            return jsonify({"success": False, "error": "Invalid file type"}), 400
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@products_bp.route('/generate-descriptions', methods=['POST'])
def generate_descriptions():
    """
    Generate 4 AI product descriptions from voice text
    
    Required fields:
    - voice_text: Transcribed text from seller's voice
    - category: Product category (optional)
    """
    try:
        data = request.get_json()
        
        voice_text = data.get('voice_text')
        category = data.get('category', 'general')
        
        if not voice_text:
            return jsonify({"success": False, "error": "Voice text required"}), 400
        
        # Generate descriptions using Gemini
        result = gemini.generate_product_descriptions(voice_text, category)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@products_bp.route('/publish', methods=['POST'])
def publish_product():
    """
    Publish product to marketplace
    
    Required fields:
    - user_id
    - title
    - description
    - price
    - image_path
    - category
    - marketplace (flipkart/ajio/myntra)
    - return_policy (optional)
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['user_id', 'title', 'description', 'price', 'image_path', 'marketplace']
        for field in required_fields:
            if field not in data:
                return jsonify({"success": False, "error": f"Missing required field: {field}"}), 400
        
        # Create product data
        product_data = {
            "title": data['title'],
            "description": data['description'],
            "price": data['price'],
            "images": [data['image_path']],
            "category_id": data.get('category', ''),
            "quantity": data.get('quantity', 1),
            "sku": data.get('sku', f"SKU{len(mock_products) + 1}")
        }
        
        # For MVP, we'll mock the marketplace publishing
        # In production, use actual API2Cart with store_key
        store_key = f"{data['marketplace']}_{data['user_id']}"
        
        # Mock publish (comment out for actual API2Cart integration)
        product_id = f"PROD{len(mock_products) + 1}"
        product_url = f"https://{data['marketplace']}.com/product/{product_id}"
        
        # Uncomment for actual API2Cart integration:
        # result = api2cart.publish_product(store_key, product_data)
        # if not result.get("success"):
        #     return jsonify(result), 500
        # product_id = result.get("product_id")
        # product_url = result.get("product_url")
        
        # Store product in mock database
        product = {
            "product_id": product_id,
            "user_id": data['user_id'],
            "title": data['title'],
            "description": data['description'],
            "price": data['price'],
            "image_path": data['image_path'],
            "marketplace": data['marketplace'],
            "product_url": product_url,
            "return_policy": data.get('return_policy', ''),
            "stock_status": "in_stock",
            "created_at": "2026-02-11"
        }
        
        mock_products.append(product)
        
        return jsonify({
            "success": True,
            "product_id": product_id,
            "product_url": product_url,
            "message": "Product published successfully"
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@products_bp.route('/list', methods=['GET'])
def list_products():
    """
    Get all published products for a user
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        # Filter products by user_id
        user_products = [p for p in mock_products if p['user_id'] == user_id]
        
        # Sort by created_at (newest first)
        user_products.sort(key=lambda x: x.get('created_at', ''), reverse=True)
        
        return jsonify({
            "success": True,
            "products": user_products,
            "count": len(user_products)
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@products_bp.route('/<product_id>/stock', methods=['PUT'])
def update_stock(product_id):
    """
    Update product stock status
    """
    try:
        data = request.get_json()
        stock_status = data.get('stock_status')  # in_stock / out_of_stock
        
        # Find and update product
        for product in mock_products:
            if product['product_id'] == product_id:
                product['stock_status'] = stock_status
                return jsonify({
                    "success": True,
                    "message": "Stock status updated"
                })
        
        return jsonify({"success": False, "error": "Product not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@products_bp.route('/<product_id>/price', methods=['PUT'])
def update_price(product_id):
    """
    Update product price
    """
    try:
        data = request.get_json()
        new_price = data.get('price')
        
        # Find and update product
        for product in mock_products:
            if product['product_id'] == product_id:
                product['price'] = new_price
                return jsonify({
                    "success": True,
                    "message": "Price updated"
                })
        
        return jsonify({"success": False, "error": "Product not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@products_bp.route('/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    """
    Delete a product
    """
    try:
        global mock_products
        mock_products = [p for p in mock_products if p['product_id'] != product_id]
        
        return jsonify({
            "success": True,
            "message": "Product deleted"
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
