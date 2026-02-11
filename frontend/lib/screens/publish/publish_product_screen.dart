import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart'; // For kIsWeb
import 'package:image_picker/image_picker.dart';
import 'package:provider/provider.dart';
import '../../services/auth_service.dart';
import '../../services/api_service.dart';

class PublishProductScreen extends StatefulWidget {
  const PublishProductScreen({super.key});

  @override
  State<PublishProductScreen> createState() => _PublishProductScreenState();
}

class _PublishProductScreenState extends State<PublishProductScreen> {
  final _titleController = TextEditingController();
  final _priceController = TextEditingController();
  final _returnPolicyController = TextEditingController(); // Optional
  
  // Image state
  XFile? _imageFile;
  String? _uploadedImagePath;
  bool _isUploadingImage = false;

  // Voice state
  bool _isRecording = false;
  String? _voiceText;
  List<dynamic> _aiDescriptions = [];
  int _selectedDescIndex = -1;
  bool _isGeneratingDesc = false;

  // Publish state
  bool _isPublishing = false;
  String _selectedMarketplace = 'flipkart';

  Future<void> _pickImage() async {
    final ImagePicker picker = ImagePicker();
    final XFile? image = await picker.pickImage(source: ImageSource.gallery);
    
    if (image != null) {
      setState(() {
        _imageFile = image;
        _isUploadingImage = true;
      });

      // Upload to backend (or mock on Web)
      final result = await ApiService.uploadImage(image);
      
      setState(() {
        _isUploadingImage = false;
        if (result['success'] == true) {
          _uploadedImagePath = result['image_path'];
        } else {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text('Image upload failed: ${result['error']}'))
          );
        }
      });
    }
  }

  Future<void> _recordVoice() async {
    // Simulate recording for Web
    setState(() => _isRecording = true);
    
    // Simulate 2 seconds or recording
    await Future.delayed(const Duration(seconds: 2));
    
    setState(() => _isRecording = false);
    
    // Call API (will use mock on Web)
    _processVoice(null); 
  }

  Future<void> _processVoice(dynamic audioFile) async {
    setState(() => _isGeneratingDesc = true);
    
    // 1. Convert Speech to Text
    final sttResult = await ApiService.speechToText(audioFile);
    
    if (sttResult['success'] == true) {
      setState(() => _voiceText = sttResult['text']);
      
      // 2. Generate Descriptions
      final descResult = await ApiService.generateDescriptions(
        _voiceText!,
        'clothing', // Hardcoded category for MVP
      );
      
      if (descResult['success'] == true) {
        setState(() {
          _aiDescriptions = descResult['descriptions'];
          if (_aiDescriptions.isNotEmpty) {
            _selectedDescIndex = 0;
            // Auto-fill title if available or first desc words
            if (_titleController.text.isEmpty) {
              _titleController.text = "Handcrafted Product"; 
            }
          }
        });
      } else {
         ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('AI Generation failed: ${descResult['error']}'))
        );
      }
    } else {
       ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Speech to text failed: ${sttResult['error']}'))
        );
    }
    
    setState(() => _isGeneratingDesc = false);
  }

  Future<void> _publish() async {
    if (_uploadedImagePath == null) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please upload an image')));
      return;
    }
    if (_selectedDescIndex == -1 && _aiDescriptions.isEmpty) {
       ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please generate a description')));
      return;
    }
    if (_priceController.text.isEmpty) {
       ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please enter a price')));
      return;
    }

    setState(() => _isPublishing = true);
    
    final authService = Provider.of<AuthService>(context, listen: false);
    final description = _aiDescriptions.isNotEmpty 
        ? _aiDescriptions[_selectedDescIndex] 
        : _voiceText ?? '';

    final result = await ApiService.publishProduct(
      userId: authService.userId ?? 'test_user',
      title: _titleController.text,
      description: description,
      price: double.tryParse(_priceController.text) ?? 0.0,
      imagePath: _uploadedImagePath!,
      marketplace: _selectedMarketplace,
      returnPolicy: _returnPolicyController.text,
    );
    
    setState(() => _isPublishing = false);
    
    if (result['success'] == true) {
      showDialog(
        context: context,
        builder: (_) => AlertDialog(
          title: const Text('Success!'),
          content: const Text('Product published successfully to Marketplace'),
          actions: [
            TextButton(
              onPressed: () {
                Navigator.pop(context); // Close dialog
                // Reset form
                setState(() {
                  _imageFile = null;
                  _uploadedImagePath = null;
                  _voiceText = null;
                  _aiDescriptions = [];
                  _titleController.clear();
                  _priceController.clear();
                });
              },
              child: const Text('OK'),
            )
          ],
        )
      );
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Publishing failed: ${result['error']}'))
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: () => FocusScope.of(context).unfocus(),
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            // Image Section
            GestureDetector(
              onTap: _pickImage,
              child: Container(
                height: 200,
                decoration: BoxDecoration(
                  color: Colors.grey[200],
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(color: Colors.grey[300]!),
                ),
                child: _imageFile != null
                    ? (_uploadedImagePath != null 
                        ? (kIsWeb 
                            ? Image.network(_uploadedImagePath!, fit: BoxFit.cover) // Mock URL for web
                            : const Icon(Icons.check_circle, size: 50, color: Colors.green)) // Android/Other
                        : const Center(child: CircularProgressIndicator()))
                    : const Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: [
                          Icon(Icons.add_a_photo, size: 50, color: Colors.grey),
                          SizedBox(height: 8),
                          Text('Tap to add photo', style: TextStyle(color: Colors.grey)),
                        ],
                      ),
              ),
            ),
            
            const SizedBox(height: 24),
            
            // Voice Section
            const Text('Product Description', style: TextStyle(fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                border: Border.all(color: Colors.grey[300]!),
                borderRadius: BorderRadius.circular(12),
              ),
              child: Column(
                children: [
                  GestureDetector(
                    onTap: _isRecording ? null : _recordVoice,
                    child: CircleAvatar(
                      radius: 30,
                      backgroundColor: _isRecording ? Colors.red : const Color(0xFF6C63FF),
                      child: Icon(
                        _isRecording ? Icons.stop : Icons.mic, 
                        color: Colors.white, size: 30
                      ),
                    ),
                  ),
                  const SizedBox(height: 8),
                  Text(_isRecording ? 'Recording...' : 'Tap mic to describe product'),
                  if (_isGeneratingDesc) ...[
                    const SizedBox(height: 16),
                    const CircularProgressIndicator(),
                    const Text('Generating AI descriptions...'),
                  ],
                  if (_voiceText != null && !_isGeneratingDesc) ...[
                     const SizedBox(height: 16),
                     Text('Voice: "$_voiceText"', style: const TextStyle(fontStyle: FontStyle.italic)),
                  ]
                ],
              ),
            ),
            
            if (_aiDescriptions.isNotEmpty) ...[
              const SizedBox(height: 24),
              const Text('Select Description (AI Generated)', style: TextStyle(fontWeight: FontWeight.bold)),
              const SizedBox(height: 8),
              ...List.generate(_aiDescriptions.length, (index) {
                return RadioListTile(
                  title: Text(_aiDescriptions[index]),
                  value: index,
                  groupValue: _selectedDescIndex,
                  onChanged: (val) {
                    setState(() => _selectedDescIndex = val!);
                  },
                );
              }),
            ],
            
            const SizedBox(height: 24),
            
            // Price & Details
            TextField(
              controller: _titleController,
              decoration: const InputDecoration(
                labelText: 'Product Title',
                border: OutlineInputBorder(),
              ),
            ),
            const SizedBox(height: 16),
            TextField(
              controller: _priceController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(
                labelText: 'Price (₹)',
                border: OutlineInputBorder(),
              ),
            ),
            
            const SizedBox(height: 24),
            
            ElevatedButton(
              onPressed: _isPublishing ? null : _publish,
              style: ElevatedButton.styleFrom(
                backgroundColor: const Color(0xFF6C63FF),
                foregroundColor: Colors.white,
                padding: const EdgeInsets.symmetric(vertical: 16),
              ),
              child: _isPublishing 
                  ? const CircularProgressIndicator(color: Colors.white)
                  : const Text('PUBLISH PRODUCT'),
            ),
          ],
        ),
      ),
    );
  }
}
