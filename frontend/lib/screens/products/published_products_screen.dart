import 'package:flutter/material.dart';

class PublishedProductsScreen extends StatelessWidget {
  const PublishedProductsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Icon(Icons.inventory_2, size: 100, color: Colors.grey),
          const SizedBox(height: 16),
          const Text('Published Products', style: TextStyle(fontSize: 24)),
          const SizedBox(height: 8),
          const Text('Your products will appear here'),
        ],
      ),
    );
  }
}
