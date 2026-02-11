# MarkItUp - AI Seller Enablement Platform

**Empowering rural artisans and small business sellers to succeed in digital commerce**

## 🚀 Quick Start

### Backend Setup

1. **Install Python dependencies:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Run the Flask server:**
```bash
python app.py
```

The backend will start on `http://127.0.0.1:5000`

### Frontend Setup

1. **Install Flutter dependencies:**
```bash
cd frontend
flutter pub get
```

2. **Run the app:**
```bash
flutter run
```

## 📱 Features

### ✅ MVP Features (Completed)

1. **Publish New Product** (Under 3 minutes!)
   - 📸 Image capture/upload with automatic background removal (PhotoRoom)
   - 🎤 Voice description in Telugu (Whisper AI)
   - 🤖 4 AI-generated SEO descriptions (Gemini)
   - 🛒 One-click marketplace publishing (API2Cart)

2. **Published Products**
   - View all products
   - Toggle stock status
   - Edit prices dynamically
   - Delete products

3. **Orders Management**
   - New orders with accept/reject
   - Shipped orders with tracking
   - Delivered orders with reviews
   - Auto-translated customer reviews

4. **Cancellations & Returns**
   - Track cancelled orders
   - View return reasons
   - Refund status

5. **Seller Profile**
   - Shop details and ratings
   - Social media links
   - Marketplace status (Flipkart/Ajio/Myntra)
   - Customer reviews with star ratings
   - Book 1-to-1 e-commerce guidance

## 🔑 API Keys

The following API keys are configured in `backend/config.py`:

- **Gemini AI**: `AIzaSyD0fpXvRlkZes_d2Zu2tI0-rQiuz-CBQW0`
- **API2Cart**: `a3640d2adc5a6aef7ee2942015d2553b`
- **PhotoRoom**: `sandbox_sk_pr_default_b4ddb99549d4d6c401d1a4e28f875ef533421ea3`
- **LateAPI**: `sk_5ddbe8553f76f5d4688be60a637a2b1e5162e5995070b1ebc8c54126ffc55fcb`

## 🎯 Core Technology Stack

- **Frontend**: Flutter (Mobile-first)
- **Backend**: Python Flask
- **Database**: Firebase (Mock storage for MVP)
- **Speech-to-Text**: OpenAI Whisper
- **AI Descriptions**: Google Gemini
- **Background Removal**: PhotoRoom API
- **Marketplace Integration**: API2Cart
- **Social Media**: Ayrshare API

## 📋 API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new seller
- `POST /api/auth/login` - Login seller
- `POST /api/auth/verify` - Verify token

### Products
- `POST /api/products/upload-image` - Upload & process image
- `POST /api/products/generate-descriptions` - Generate AI descriptions
- `POST /api/products/publish` - Publish to marketplace
- `GET /api/products/list` - Get all products
- `PUT /api/products/:id/stock` - Update stock
- `PUT /api/products/:id/price` - Update price
- `DELETE /api/products/:id` - Delete product

### Orders
- `GET /api/orders/new` - Get new orders
- `GET /api/orders/shipped` - Get shipped orders
- `GET /api/orders/delivered` - Get delivered orders
- `GET /api/orders/cancelled` - Get cancelled orders
- `POST /api/orders/:id/accept` - Accept order
- `POST /api/orders/:id/reject` - Reject order

### Profile
- `GET /api/profile` - Get seller profile
- `PUT /api/profile` - Update profile
- `GET /api/profile/ratings` - Get ratings & reviews

### Speech-to-Text
- `POST /api/speech-to-text` - Convert audio to text

## 🧪 Testing the App

### Test Flow (3-Minute Product Listing)

1. **Signup**: Create account with shop details
2. **Login**: Login with credentials
3. **Publish Product**:
   - Take/upload product photo
   - Record voice description in Telugu
   - Select AI-generated description
   - Add price and marketplace
   - Publish!

### Test Credentials

For quick testing, you can create a test account or use mock authentication.

## 📁 Project Structure

```
MarkItUp/
├── backend/
│   ├── app.py                 # Main Flask app
│   ├── config.py              # API keys & config
│   ├── requirements.txt       # Python dependencies
│   ├── api/
│   │   ├── auth.py           # Authentication endpoints
│   │   ├── products.py       # Product endpoints
│   │   ├── orders.py         # Order endpoints
│   │   └── profile.py        # Profile endpoints
│   └── services/
│       ├── photoroom.py      # PhotoRoom integration
│       ├── gemini.py         # Gemini AI integration
│       └── api2cart.py       # Marketplace integration
├── frontend/
│   ├── lib/
│   │   ├── main.dart         # App entry
│   │   ├── services/         # API services
│   │   └── screens/          # UI screens
│   └── pubspec.yaml          # Flutter dependencies
└── README.md
```

## 🎨 UI Highlights

- **Instagram-style login** with gradient backgrounds
- **Modern Material 3 design** with vibrant colors
- **Smooth animations** and transitions
- **Bottom navigation** with 5 tabs
- **Voice recording UI** with waveform animation
- **Star ratings** and review displays
- **Marketplace status badges**

## 🚧 Known Limitations (MVP)

- Firebase credentials not configured (using mock storage)
- PhotoRoom API in sandbox mode
- API2Cart requires actual marketplace seller accounts
- Social media posting requires Ayrshare setup
- Offline caching not fully implemented

## 🔮 Future Enhancements (Phase 2 & 3)

- Multi-language UI (Hindi, Tamil, Bengali, etc.)
- Farm products catalog
- AI demand-based pricing
- WhatsApp catalog integration
- Automated invoice generation
- Analytics dashboard
- Real-time order notifications

## 📞 Support

For e-commerce guidance and support, use the "Book 1-to-1 Guidance Session" button in the Profile tab.

## 📄 License

© 2026 MarkItUp - Empowering Rural Sellers

---

**Made with ❤️ for rural artisans and small business sellers across India**
