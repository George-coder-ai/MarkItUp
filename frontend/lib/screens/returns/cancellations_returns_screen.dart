import 'package:flutter/material.dart';

class CancellationsReturnsScreen extends StatelessWidget {
  const CancellationsReturnsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          const Icon(Icons.assignment_return, size: 100, color: Colors.grey),
          const SizedBox(height: 16),
          const Text('Cancellations & Returns', style: TextStyle(fontSize: 24)),
          const SizedBox(height: 8),
          const Text('Returns will appear here'),
        ],
      ),
    );
  }
}
