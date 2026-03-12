# 🥘 The Great Biryani System

A professional, feature-rich terminal-based Biryani ordering and management system built with Python and the [Rich](https://github.com/Textualize/rich) library.

## ✨ Features

### 👑 Admin Mode
- **Secure Access**: Password-protected entry (Default: `admin123`).
- **Live Analytics**: Real-time dashboard with:
  - Total Revenue and Total Orders tracking.
  - Revenue Split visualization (Veg vs Non-Veg).
  - Performance Metrics (Auto-calculating Top Selling items).
- **Recipe Management**: Robust tools to add, delete, and view the entire recipe database.

### 👤 User Mode
- **Transparent Pricing**: "What you see is what you pay" — prices include 5% GST and clearly highlight platform fees upfront.
- **Detailed Search**: Instant filtering by name or recipe type.
- **Deep Insights**: Explore authentic recipes with detailed ingredients (Oil/Ghee, Onions, Ginger-Garlic, etc.) and accurate nutritional data (Calories, Protein, Fat, Carbs).
- **Smart Cart**: Full bill breakdown with taxes and fees before you commit.
- **Payment Selection**: Simulated payment flows for UPI, Credit Card, and Cash.
- **Digital Receipts**: Professional, beautifully formatted receipts generated after every successful order.

## 🍛 Authentic Varieties
Experience 7 diverse regional and dietary-specific biryanis:
- **Hyderabadi Chicken**: The classic spice bomb.
- **Lucknowi Mutton**: Fragrant and royal.
- **Kolkata Mutton**: Signature style with potatoes and boiled eggs.
- **Thalassery Chicken**: Kerala's pride with aromatic short-grain Khaima rice.
- **Paneer Tikka Biryani**: A premium vegetarian delight.
- **Egg Dum Biryani**: High protein and flavor-packed.
- **Mushroom Masala Biryani**: Earthy and rich vegetarian option.

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.12 or higher.
- [uv](https://github.com/astral-sh/uv) (recommended) or `pip`.

### Setup
1. **Clone the repository**:
   ```bash
   git@github.com:VaibhavKrMishr/thegreatbriyani-TermialBased-.git
   cd thegreatbriyaniTermialBasedProject
   ```

2. **Sync dependencies**:
   Using `uv`:
   ```bash
   uv sync
   ```
   *Or using pip:*
   ```bash
   pip install rich
   ```

3. **Run the application**:
   ```bash
   uv run main.py
   ```

## 📁 Project Structure
- `main.py`: Light orchestrator and role selector.
- `config.py`: Central configuration, constants, and shared Rich console.
- `database.py`: DataManager for handling JSON persistence and automated popularity logic.
- `admin_features.py`: Analytical widgets and management interface.
- `user_features.py`: Menu browsing, cart logic, and checkout flow.
- `recipes.json`: Master template data.
- `biryani_data.json`: Live database storing orders, revenue, and popularity.

## 🚀 Technologies Used
- **Python**: Core logic.
- **Rich**: Stunning terminal UI (Tables, Panels, Progress Bars, Prompts).
- **JSON**: Lightweight persistence layer.

---
*Built with ❤️ for Biryani lovers.*
