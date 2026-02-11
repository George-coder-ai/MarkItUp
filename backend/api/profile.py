from flask import Blueprint, request, jsonify

profile_bp = Blueprint('profile', __name__)

# Mock profile storage for MVP
mock_profiles = {
    "user_1": {
        "user_id": "user_1",
        "seller_name": "Lakshmi Devi",
        "shop_name": "Lakshmi Handlooms",
        "email": "lakshmi@example.com",
        "phone": "+91 9876543210",
        "address": "Pochampally, Telangana",
        "shop_logo": "https://via.placeholder.com/150",
        "social_media": {
            "instagram": "https://instagram.com/lakshmihandlooms",
            "facebook": "https://facebook.com/lakshmihandlooms",
            "whatsapp": "+919876543210"
        },
        "marketplaces": {
            "flipkart": "active",
            "ajio": "active",
            "myntra": "inactive"
        },
        "rating": 4.5,
        "total_reviews": 127
    }
}

@profile_bp.route('', methods=['GET'])
def get_profile():
    """
    Get seller profile
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        profile = mock_profiles.get(user_id)
        
        if profile:
            return jsonify({
                "success": True,
                "profile": profile
            })
        else:
            return jsonify({"success": False, "error": "Profile not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@profile_bp.route('', methods=['PUT'])
def update_profile():
    """
    Update seller profile
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        if user_id in mock_profiles:
            # Update profile fields
            profile = mock_profiles[user_id]
            
            if 'seller_name' in data:
                profile['seller_name'] = data['seller_name']
            if 'shop_name' in data:
                profile['shop_name'] = data['shop_name']
            if 'phone' in data:
                profile['phone'] = data['phone']
            if 'address' in data:
                profile['address'] = data['address']
            if 'social_media' in data:
                profile['social_media'].update(data['social_media'])
            if 'marketplaces' in data:
                profile['marketplaces'].update(data['marketplaces'])
            
            return jsonify({
                "success": True,
                "message": "Profile updated successfully",
                "profile": profile
            })
        else:
            return jsonify({"success": False, "error": "Profile not found"}), 404
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@profile_bp.route('/ratings', methods=['GET'])
def get_ratings():
    """
    Get seller ratings and reviews
    """
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        # Mock reviews
        reviews = [
            {
                "review_id": "REV001",
                "customer_name": "Priya Sharma",
                "rating": 5,
                "comment": "Beautiful handloom saree! Excellent quality and fast delivery.",
                "date": "2026-02-10"
            },
            {
                "review_id": "REV002",
                "customer_name": "Anjali Reddy",
                "rating": 4,
                "comment": "Good product, slightly delayed delivery but worth the wait.",
                "date": "2026-02-09"
            },
            {
                "review_id": "REV003",
                "customer_name": "Meera Patel",
                "rating": 5,
                "comment": "Absolutely loved the traditional design. Will order again!",
                "date": "2026-02-08"
            }
        ]
        
        profile = mock_profiles.get(user_id, {})
        
        return jsonify({
            "success": True,
            "rating": profile.get('rating', 0),
            "total_reviews": profile.get('total_reviews', 0),
            "reviews": reviews
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@profile_bp.route('/book-session', methods=['POST'])
def book_session():
    """
    Book 1-to-1 e-commerce guidance session
    """
    try:
        data = request.get_json()
        user_id = data.get('user_id')
        preferred_date = data.get('preferred_date')
        preferred_time = data.get('preferred_time')
        topic = data.get('topic', 'General e-commerce guidance')
        
        if not user_id:
            return jsonify({"success": False, "error": "User ID required"}), 400
        
        # Mock session booking
        session = {
            "session_id": f"SESSION{user_id}001",
            "user_id": user_id,
            "preferred_date": preferred_date,
            "preferred_time": preferred_time,
            "topic": topic,
            "status": "pending",
            "message": "Your session request has been received. Our team will contact you shortly."
        }
        
        return jsonify({
            "success": True,
            "session": session
        })
    
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500
