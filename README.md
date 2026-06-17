# 🛍️ E-Commerce Management System

A complete Python-based e-commerce platform with product management, customer management, order processing, multiple payment methods, and multi-channel notifications.

---

## 📋 Project Overview

This e-commerce system provides a complete solution for managing:
- **Products** - Add, update, delete products with inventory management
- **Customers** - Customer registration and profile management
- **Orders** - Order placement, tracking, and status updates
- **Payments** - Multiple payment methods (UPI, Card, Cash on Delivery)
- **Notifications** - Multi-channel alerts (Email, SMS, WhatsApp)
- **Reports** - Sales analytics and business reports

---

## 📁 Project Structure

```
E_Commerce/
├── main.py                          # Main entry point
├── README.md                        # Project documentation
│
├── products/                        # Product Management
│   ├── __init__.py
│   ├── product.py                  # Product class definition
│   ├── product_manager.py          # CRUD operations for products
│   └── inventory.py                # Stock management
│
├── customers/                       # Customer Management
│   ├── __init__.py
│   ├── customer.py                 # Customer class definition
│   └── customer_manager.py         # CRUD operations for customers
│
├── orders/                          # Order Management
│   ├── __init__.py
│   ├── order.py                    # Order class definition
│   └── order_manager.py            # Order processing & tracking
│
├── payments/                        # Payment Processing
│   ├── __init__.py
│   ├── payment.py                  # Base payment class
│   ├── upi.py                      # UPI payment method
│   ├── card.py                     # Credit/Debit card payments
│   └── cash.py                     # Cash on Delivery method
│
├── notifications/                   # Customer Notifications
│   ├── __init__.py
│   ├── email.py                    # Email notifications
│   ├── sms.py                      # SMS alerts
│   └── whatsapp.py                 # WhatsApp messages
│
├── reports/                         # Business Reports
│   ├── __init__.py
│   └── report_manager.py           # Analytics & reporting
│
└── data/                            # Data Storage (JSON files)
    ├── products.json               # Product database
    ├── customers.json              # Customer database
    └── orders.json                 # Order history
```

---

## 🎯 Key Features

### 1. **Product Management** 📦
- Add new products with name, price, description, stock
- Update product details
- Delete products from catalog
- Track inventory levels
- Manage product categories

### 2. **Customer Management** 👥
- Register new customers
- Store customer profiles (name, email, phone, address)
- Update customer information
- Maintain customer history

### 3. **Order Processing** 🛒
- Create orders with multiple items
- Calculate total price
- Track order status (pending, confirmed, shipped, delivered)
- Maintain complete order history
- Apply discounts and coupon codes

### 4. **Payment Methods** 💳
- **Card Payment** - Credit/Debit card processing
- **UPI Payment** - Unified Payments Interface for instant transfers
- **Cash on Delivery** - Pay when product is delivered
- Secure payment validation and confirmation

### 5. **Notifications** 📲
- **Email** - Order confirmations, receipts, promotional emails
- **SMS** - Order status updates, delivery alerts
- **WhatsApp** - Real-time order notifications, customer support messages

### 6. **Reports & Analytics** 📊
- Sales reports by date/period
- Customer purchase history
- Product performance analysis
- Revenue analytics
- Inventory reports

---

## 🚀 Getting Started

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to project directory:**
```bash
cd E_Commerce
```

2. **Install dependencies (if needed):**
```bash
pip install -r requirements.txt
```

3. **Initialize data files:**
   - JSON files in `data/` folder will auto-create when first accessed

---

## 💻 Usage

### Run the Main Application
```bash
python main.py
```

### Example Workflows

**Create a Product:**
```python
from products.product_manager import ProductManager

pm = ProductManager()
pm.add_product("Laptop", 50000, "Dell XPS 13", 10)
```

**Register a Customer:**
```python
from customers.customer_manager import CustomerManager

cm = CustomerManager()
cm.register_customer("John Doe", "john@email.com", "9876543210", "123 Main St")
```

**Create an Order:**
```python
from orders.order_manager import OrderManager

om = OrderManager()
order = om.create_order("CUST001", ["PROD001", "PROD002"], 75000)
```

**Process Payment:**
```python
from payments.card import CardPayment

card = CardPayment("1234567890123456", "John Doe", "12/25", "123")
card.process_payment(75000)
```

**Send Notifications:**
```python
from notifications.whatsapp import WhatsAppNotification

whatsapp = WhatsAppNotification()
whatsapp.send("9876543210", "Your order has been confirmed!")
```

**Generate Reports:**
```python
from reports.report_manager import ReportManager

rm = ReportManager()
sales_report = rm.get_sales_report("2024-01-01", "2024-12-31")
```

---

## 📊 Data Structure

### products.json
```json
{
  "PROD001": {
    "name": "Laptop",
    "price": 50000,
    "description": "Dell XPS 13",
    "stock": 10,
    "category": "Electronics"
  }
}
```

### customers.json
```json
{
  "CUST001": {
    "name": "John Doe",
    "email": "john@email.com",
    "phone": "9876543210",
    "address": "123 Main St"
  }
}
```

### orders.json
```json
{
  "ORD001": {
    "customer_id": "CUST001",
    "products": ["PROD001", "PROD002"],
    "total": 75000,
    "status": "confirmed",
    "payment_method": "card",
    "date": "2024-01-15"
  }
}
```

---

## 🔧 Module Details

### Products Module
- Handles product catalog management
- Tracks inventory and stock levels
- Supports product categories and filters

### Customers Module
- Manages customer registration and profiles
- Stores customer contact and address information
- Maintains customer preferences

### Orders Module
- Processes customer orders
- Tracks order lifecycle
- Manages order status updates
- Calculates totals and taxes

### Payments Module
- Secure payment processing
- Supports multiple payment gateways
- Validates payment information
- Generates payment receipts

### Notifications Module
- Multi-channel communication
- Real-time order updates
- Automated alerts
- Customer support messages

### Reports Module
- Business analytics
- Sales performance metrics
- Customer insights
- Inventory analysis

---

## 🔒 Security Features

- Data validation for all inputs
- Payment information encryption
- Secure JSON storage (consider migration to database)
- Error handling and logging
- Input sanitization

---

## 🚀 Future Enhancements

- [ ] Database integration (MySQL/PostgreSQL)
- [ ] REST API endpoints
- [ ] Admin dashboard/UI
- [ ] Automated email confirmations
- [ ] Real SMS/WhatsApp integration
- [ ] Advanced reporting and analytics
- [ ] User authentication system
- [ ] Shopping cart functionality
- [ ] Product reviews and ratings
- [ ] Discount codes and loyalty program

---

## 📞 Support & Contact

For questions or issues, please refer to the module documentation or contact the development team.

---

## 📄 License

This project is open source and available under the MIT License.

---

**Happy E-Selling! 🎉**
