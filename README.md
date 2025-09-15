# Shopy - Beautiful E-commerce Application

A modern, beginner-friendly full-stack e-commerce website built with React and FastAPI, featuring a beautiful design with dark mode support.

## 🎨 Design Theme

**Beautiful Modern UI with Dark Mode**
- **Medium Gray Navigation Bar** - Professional and elegant
- **Beautiful Color Palette** - Indigo, purple, and cyan accents
- **Dark Mode Toggle** - Switch between light and dark themes
- **Perfect Alignment** - Clean, organized layout with consistent spacing
- **Smooth Animations** - Subtle hover effects and transitions
- **Responsive Design** - Works perfectly on all devices

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python init_db.py
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## 🌐 Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://127.0.0.1:8000
- **API Docs**: http://127.0.0.1:8000/docs

## 👤 Demo Account

- **Email**: demo@shopy.com
- **Password**: demo123

## ✨ Features

- **Modern UI**: Gray and white theme with clean design
- **Product Catalog**: 60+ sample products across 4 categories
- **Shopping Cart**: Add, remove, and manage cart items
- **User Authentication**: Login and registration
- **Order Management**: View order history and status
- **Responsive Design**: Works on desktop and mobile
- **Search & Filter**: Find products by name or category

## 🛠️ Tech Stack

### Frontend
- React 18
- React Router
- Axios
- CSS Variables for theming

### Backend
- FastAPI
- SQLAlchemy
- SQLite
- Uvicorn

## 📱 Categories

- **Mobiles**: Smartphones and accessories
- **Fashion**: Clothing and accessories
- **Electronics**: Gadgets and devices
- **Kitchen**: Appliances and cookware

## 🎯 Key Components

- **Home Page**: Hero banner with search and featured products
- **Products Page**: Grid view with filtering and search
- **Cart Page**: Shopping cart with quantity controls
- **Orders Page**: Order history with status tracking
- **Auth Pages**: Login and registration forms
- **Dark Mode Toggle**: Beautiful theme switcher in navbar

## 🔧 API Endpoints

- `GET /products/` - List all products
- `GET /products/categories/list` - Get categories
- `POST /auth/login` - User login
- `POST /auth/register` - User registration
- `GET /cart/{user_id}` - Get user's cart
- `POST /cart/add` - Add item to cart
- `GET /orders/{user_id}` - Get user's orders
- `POST /orders/` - Place new order

## 🎨 Color Palette

### Light Mode
- **Primary**: #0ea5e9 (Sky Blue)
- **Secondary**: #8b5cf6 (Purple)
- **Accent**: #06b6d4 (Cyan)
- **Background**: #ffffff (White)
- **Secondary Background**: #f8fafc (Light Blue-Gray)
- **Navbar**: #64748b (Medium Gray)
- **Text**: #1e293b (Dark Blue-Gray)
- **Gradient**: Sky Blue to Purple gradient

### Product Category Colors
- **Mobiles**: Sky Blue (#0ea5e9)
- **Fashion**: Pink (#ec4899)
- **Electronics**: Purple (#8b5cf6)
- **Kitchen**: Green (#10b981)

### Dark Mode
- **Background**: #0f172a (Dark Blue)
- **Secondary Background**: #1e293b (Dark Slate)
- **Navbar**: #475569 (Medium Gray)
- **Text**: #f8fafc (Light Gray)

## 🌙 Dark Mode Features

- **Automatic Theme Persistence** - Remembers user preference
- **Smooth Transitions** - Beautiful theme switching animations
- **Consistent Theming** - All components adapt to theme changes
- **Toggle Button** - Easy access in the navigation bar

## 📦 Sample Data

The application comes with 60 sample products and a demo user account for testing all features.

## 🔧 Code Quality

- **Simplified Structure** - Clean, organized code
- **Reduced Complexity** - Removed unnecessary files
- **Perfect Alignment** - Consistent spacing and layout
- **Beautiful Animations** - Smooth hover effects and transitions
- **Responsive Design** - Mobile-first approach

---

**Built with ❤️ for learning and development**
