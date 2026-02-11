import 'package:flutter/material.dart';

class OrdersScreen extends StatelessWidget {
  const OrdersScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Icon(Icons.shopping_bag, size: 100, color: Colors.grey),
          const SizedBox(height: 16),
          const Text('Orders', style: TextStyle(fontSize: 24)),
          const SizedBox(height: 8),
          const Text('Your orders will appear here'),
        ],
      ),
    );
  }
}
