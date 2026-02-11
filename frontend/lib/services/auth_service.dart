import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';

class AuthService extends ChangeNotifier {
  String? _userId;
  String? _token;
  String? _sellerName;
  String? _shopName;
  bool _isAuthenticated = false;

  // Backend API URL
  // Backend API URL
  static String get baseUrl {
    if (kIsWeb) {
      return 'http://127.0.0.1:5000/api';
    }
    return 'http://10.0.2.2:5000/api';
  }

  bool get isAuthenticated => _isAuthenticated;
  String? get userId => _userId;
  String? get sellerName => _sellerName;
  String? get shopName => _shopName;

  Future<Map<String, dynamic>> signup({
    required String sellerName,
    required String shopName,
    required String email,
    required String password,
    required String phone,
    required String address,
    required Map<String, double> location,
    required String category,
    Map<String, dynamic>? marketplaceCredentials,
    Map<String, dynamic>? socialMediaCredentials,
  }) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/auth/signup'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'seller_name': sellerName,
          'shop_name': shopName,
          'email': email,
          'password': password,
          'phone': phone,
          'address': address,
          'location': location,
          'category': category,
          'marketplace_credentials': marketplaceCredentials ?? {},
          'social_media_credentials': socialMediaCredentials ?? {},
        }),
      );

      final data = jsonDecode(response.body);
      return data;
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  Future<Map<String, dynamic>> login(String email, String password) async {
    try {
      final response = await http.post(
        Uri.parse('$baseUrl/auth/login'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'email': email,
          'password': password,
        }),
      );

      final data = jsonDecode(response.body);

      if (data['success'] == true) {
        _userId = data['user_id'];
        _token = data['token'];
        _sellerName = data['seller_name'];
        _shopName = data['shop_name'];
        _isAuthenticated = true;
        notifyListeners();
      }

      return data;
    } catch (e) {
      return {'success': false, 'error': e.toString()};
    }
  }

  void logout() {
    _userId = null;
    _token = null;
    _sellerName = null;
    _shopName = null;
    _isAuthenticated = false;
    notifyListeners();
  }
}
