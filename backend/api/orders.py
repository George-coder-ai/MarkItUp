from flask import Blueprint, request, jsonify
from services.api2cart import API2CartService
from services.gemini import GeminiService

orders_bp = Blueprint('orders', __name__)

# Initialize services
api2cart = API2CartService()
gemini = GeminiService()

# Mock orders storage for MVP
mock_orders = [
    {
        "order_id": "ORD001",
        "user_id": "user_1",
        "product_title": "Handloom Saree",
        "customer_name": "Priya Sharma",
        "status": "new",
        "price": 2500,
        "packing_deadline": "2026-02-12",
        "shipping_deadline": "2026-02-13",
        "created_at": "2026-02-11"
    },
    {
        "order_id": "ORD002",
        "user_id": "user_1",
        "product_title": "Silver Necklace",
        "customer_name": "Anjali Reddy",
        "status": "shipped",
        "price": 3500,
        "tracking_number": "TRACK123456",
        "courier": "Delhivery",
        "created_at": "2026-02-10"
    }
]

@orders_bp.route('/sync', methods=['POST'])
def sync_orders():
    """
    Sync orders from marketplace using API2Cart
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        marketplace = data.get('marketplace', 'flipkart')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        # For MVP, return mock orders
        # In production, use API2Cart
        # store_key = f"{marketplace}_{user_id}"
        # result = api2cart.sync_orders(store_key)
        
        return jsonify({
            "success": True,
            "orders": mock_orders,
            "count": len(mock_orders),
            "message": "Orders synced successfully"
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/new', methods=['GET'])
def get_new_orders():
    """
    Get new orders (pending acceptance)
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        new_orders = [o for o in mock_orders if o['user_id'] == user_id and o['status'] == 'new']
        
        return jsonify({
            "success": True,
            "orders": new_orders,
            "count": len(new_orders)
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/shipped', methods=['GET'])
def get_shipped_orders():
    """
    Get shipped orders
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        shipped_orders = [o for o in mock_orders if o['user_id'] == user_id and o['status'] == 'shipped']
        
        return jsonify({
            "success": True,
            "orders": shipped_orders,
            "count": len(shipped_orders)
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/delivered', methods=['GET'])
def get_delivered_orders():
    """
    Get delivered orders with reviews
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        delivered_orders = [o for o in mock_orders if o['user_id'] == user_id and o['status'] == 'delivered']
        
        # Add mock reviews
        for order in delivered_orders:
            order['review'] = {
                "rating": 5,
                "comment": "Excellent product! Very happy with the quality.",
                "customer_name": order.get('customer_name', 'Customer')
            }
        
        return jsonify({
            "success": True,
            "orders": delivered_orders,
            "count": len(delivered_orders)
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/cancelled', methods=['GET'])
def get_cancelled_orders():
    """
    Get cancelled and returned orders
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        cancelled_orders = [o for o in mock_orders if o['user_id'] == user_id and o['status'] in ['cancelled', 'returned']]
        
        return jsonify({
            "success": True,
            "orders": cancelled_orders,
            "count": len(cancelled_orders)
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/<order_id>/accept', methods=['POST'])
def accept_order(order_id):
    """
    Accept a new order
    """
    try:
        # Find and update order
        for order in mock_orders:
            if order['order_id'] == order_id:
                order['status'] = 'accepted'
                return jsonify({
                    "success": True,
                    "message": "Order accepted"
                })
        
        return jsonify({"success": False, "error": "Order not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/<order_id>/reject', methods=['POST'])
def reject_order(order_id):
    """
    Reject an order with reason
    """
    try:
        data = request.get_json()
        reason = data.get('reason', 'No reason provided')
        
        # Find and update order
        for order in mock_orders:
            if order['order_id'] == order_id:
                order['status'] = 'rejected'
                order['rejection_reason'] = reason
                return jsonify({
                    "success": True,
                    "message": "Order rejected"
                })
        
        return jsonify({"success": False, "error": "Order not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@orders_bp.route('/reviews/translate', methods=['POST'])
def translate_review():
    """
    Translate customer review to seller's native language
    """
    try:
        data = request.get_json()
        review_text = data.get('review_text')
        target_language = data.get('target_language', 'telugu')
        
        if not review_text:
            return jsonify({"success": False, "error": "Review text required"}), 400
        
        # Use Gemini to translate
        prompt = f"Translate this customer review to {target_language}: '{review_text}'"
        
        result = gemini.model.generate_content(prompt)
        
        return jsonify({
            "success": True,
            "original_text": review_text,
            "translated_text": result.text.strip(),
            "language": target_language
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
