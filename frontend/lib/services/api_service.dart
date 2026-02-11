import 'package:http/http.dart' as http;
import 'dart:convert';
import 'package:flutter/foundation.dart';

class ApiService {
  static String get baseUrl {
    if (kIsWeb) {
      return 'http://127.0.0.1:5000/api';
    }
    return 'http://10.0.2.2:5000/api';
  }

  // Speech to Text
  static Future<Map<String, dynamic>> speechToText(dynamic audioFile) async {
    try {
      var request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/speech-to-text'),
      );

      request.files.add(
        await http.MultipartFile.fromPath('audio', audioFile.path),
      );

      var response = await request.send();
      var responseData = await response.stream.bytesToString();
      return jsonDecode(responseData);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Upload and process image
  static Future<Map<String, dynamic>> uploadImage(dynamic imageFile) async {
    try {
      if (kIsWeb) {
        // Mock response for Web
        await Future.delayed(const Duration(seconds: 2));
        return {
          'success': true, 
          'image_path': 'https://via.placeholder.com/400x400.png?text=Product+Image',
          'bg_removed': true
        };
      }

      var request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/products/upload-image'),
      );

      request.files.add(
        await http.MultipartFile.fromPath('image', imageFile.path),
      );

      var response = await request.send();
      var responseData = await response.stream.bytesToString();
      return jsonDecode(responseData);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Generate product descriptions
  static Future<Map<String, dynamic>> generateDescriptions(
    String voiceText,
    String category,
  ) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/products/generate-descriptions'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'voice_text': voiceText,
          'category': category,
        }),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Publish product
  static Future<Map<String, dynamic>> publishProduct({
    required String userId,
    required String title,
    required String description,
    required double price,
    required String imagePath,
    required String marketplace,
    String? returnPolicy,
    String? category,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/products/publish'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'user_id': userId,
          'title': title,
          'description': description,
          'price': price,
          'image_path': imagePath,
          'marketplace': marketplace,
          'return_policy': returnPolicy ?? '',
          'category': category ?? '',
        }),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Get published products
  static Future<Map<String, dynamic>> getProducts(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/products/list?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Update stock status
  static Future<Map<String, dynamic>> updateStock(
    String productId,
    String stockStatus,
  ) async {
    try {
      final response = await http.put(
        Uri.parse('$baseUrl/products/$productId/stock'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'stock_status': stockStatus}),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Update price
  static Future<Map<String, dynamic>> updatePrice(
    String productId,
    double price,
  ) async {
    try {
      final response = await http.put(
        Uri.parse('$baseUrl/products/$productId/price'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'price': price}),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Delete product
  static Future<Map<String, dynamic>> deleteProduct(String productId) async {
    try {
      final response = await http.delete(
        Uri.parse('$baseUrl/products/$productId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Get orders
  static Future<Map<String, dynamic>> getNewOrders(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/orders/new?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  static Future<Map<String, dynamic>> getShippedOrders(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/orders/shipped?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  static Future<Map<String, dynamic>> getDeliveredOrders(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/orders/delivered?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  static Future<Map<String, dynamic>> getCancelledOrders(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/orders/cancelled?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Accept/Reject orders
  static Future<Map<String, dynamic>> acceptOrder(String orderId) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/orders/$orderId/accept'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  static Future<Map<String, dynamic>> rejectOrder(
    String orderId,
    String reason,
  ) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/orders/$orderId/reject'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({'reason': reason}),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Get profile
  static Future<Map<String, dynamic>> getProfile(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/profile?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  // Get ratings
  static Future<Map<String, dynamic>> getRatings(String userId) async {
    try {
      final response = await http.get(
        Uri.parse('$baseUrl/profile/ratings?user_id=$userId'),
      );

      return jsonDecode(response.body);
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }
}
