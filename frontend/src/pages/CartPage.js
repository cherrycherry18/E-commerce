import React, { useState } from "react";
import { useCart } from "../context/CartContext";
import { useAuth } from "../context/AuthContext";
import { placeOrder } from "../services/orderService";

export default function CartPage() {
  const { items, removeItem, clearCart, updateQuantity, getTotalPrice, loading } = useCart();
  const { user } = useAuth();
  const [checkingOut, setCheckingOut] = useState(false);

  const handleCheckout = async () => {
    if (!user || !user.id) {
      alert("Please login to place order");
      return;
    }

    if (items.length === 0) {
      alert("Your cart is empty");
      return;
    }

    setCheckingOut(true);
    try {
      const orderData = {
        items: items.map(item => ({
          product_id: item.product_id,
          quantity: item.quantity,
          price: item.product?.price || 0
        }))
      };

      await placeOrder(user.id, orderData);
      alert("Order placed successfully! 🎉");
      await clearCart();
    } catch (err) {
      console.error("Checkout error:", err);
      alert("Failed to place order. Please try again.");
    } finally {
      setCheckingOut(false);
    }
  };

  const handleQuantityChange = async (productId, newQuantity) => {
    if (newQuantity <= 0) {
      await removeItem(productId);
    } else {
      await updateQuantity(productId, newQuantity);
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="loading-container">
          <div className="loading"></div>
          <span className="loading-text">Loading cart...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="page-header">
        <h2>🛒 Your Shopping Cart</h2>
        {items.length > 0 && (
          <p>{items.length} item(s) in your cart</p>
        )}
      </div>
      
      {items.length === 0 ? (
        <div className="empty-state">
          <div className="empty-cart-icon">🛒</div>
          <h3>Your cart is empty</h3>
          <p>Add some amazing products to get started!</p>
          <a href="/" className="btn btn-primary">Start Shopping</a>
        </div>
      ) : (
        <div className="cart-layout">
          <div className="cart-items">
            {items.map(item => (
              <div key={item.id} className="cart-item">
                <div className="cart-item-image">
                  <img 
                    src={item.product?.image_url} 
                    alt={item.product?.name}
                  />
                </div>
                <div className="cart-item-info">
                  <h4>{item.product?.name}</h4>
                  <p className="cart-item-brand">{item.product?.brand}</p>
                  <p className="cart-item-price">₹{item.product?.price?.toLocaleString()}</p>
                  <div className="cart-item-rating">
                    ⭐ {item.product?.rating} ({item.product?.reviews_count} reviews)
                  </div>
                </div>
                <div className="cart-item-controls">
                  <div className="quantity-controls">
                    <button 
                      onClick={() => handleQuantityChange(item.product_id, item.quantity - 1)}
                      className="quantity-btn"
                    >
                      −
                    </button>
                    <span className="quantity-display">{item.quantity}</span>
                    <button 
                      onClick={() => handleQuantityChange(item.product_id, item.quantity + 1)}
                      className="quantity-btn"
                    >
                      +
                    </button>
                  </div>
                  <div className="item-total">
                    ₹{(item.product?.price * item.quantity).toLocaleString()}
                  </div>
                  <button 
                    onClick={() => removeItem(item.product_id)}
                    className="btn btn-danger btn-sm"
                    title="Remove item"
                  >
                    🗑️
                  </button>
                </div>
              </div>
            ))}
          </div>

          <div className="cart-summary">
            <div className="summary-header">
              <h3>Order Summary</h3>
            </div>
            
            <div className="summary-details">
              <div className="summary-row">
                <span>Subtotal ({items.length} items):</span>
                <span>₹{getTotalPrice().toLocaleString()}</span>
              </div>
              <div className="summary-row">
                <span>Shipping:</span>
                <span className="free-shipping">FREE</span>
              </div>
              <div className="summary-row">
                <span>Tax:</span>
                <span>₹0</span>
              </div>
              <div className="summary-row total-row">
                <span>Total:</span>
                <span>₹{getTotalPrice().toLocaleString()}</span>
              </div>
            </div>
            
            <div className="cart-actions">
              <button 
                onClick={handleCheckout}
                disabled={checkingOut}
                className="btn btn-primary btn-large"
              >
                {checkingOut ? "⏳ Placing Order..." : "⚡ Place Order"}
              </button>
              <button 
                onClick={clearCart}
                className="btn btn-outline"
              >
                🗑️ Clear Cart
              </button>
            </div>
            
            <div className="cart-benefits">
              <div className="benefit">
                <span className="benefit-icon">🚚</span>
                <span>Free delivery on all orders</span>
              </div>
              <div className="benefit">
                <span className="benefit-icon">🔒</span>
                <span>Secure payment processing</span>
              </div>
              <div className="benefit">
                <span className="benefit-icon">↩️</span>
                <span>Easy returns & exchanges</span>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
