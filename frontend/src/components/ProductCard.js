import React, { useState } from "react";
import { Link } from "react-router-dom";
import { useCart } from "../context/CartContext";
import { useAuth } from "../context/AuthContext";
import { placeOrder } from "../services/orderService";
import "./ProductCard.css";

const ProductCard = ({ product }) => {
  const { addItem } = useCart();
  const { user } = useAuth();
  const [adding, setAdding] = useState(false);
  const [ordering, setOrdering] = useState(false);

  const handleAddToCart = async (e) => {
    e.preventDefault();
    e.stopPropagation();
    
    setAdding(true);
    try {
      await addItem(product, 1);
      alert("Product added to cart!");
    } catch (error) {
      console.error("Failed to add to cart:", error);
      alert("Failed to add product to cart");
    } finally {
      setAdding(false);
    }
  };

  const handleOrderNow = async (e) => {
    e.preventDefault();
    e.stopPropagation();
    
    if (!user) {
      alert("Please login to place an order");
      return;
    }

    setOrdering(true);
    try {
      const orderData = {
        items: [{
          product_id: product.id,
          quantity: 1,
          price: product.price
        }]
      };

      await placeOrder(user.id, orderData);
      alert("Order placed successfully! 🎉");
    } catch (error) {
      console.error("Failed to place order:", error);
      alert("Failed to place order. Please try again.");
    } finally {
      setOrdering(false);
    }
  };

  return (
    <div className="product-card" data-category={product.category}>
      <Link to={`/product/${product.id}`} className="product-link">
        <img src={product.image_url} alt={product.name} />
        <div className="product-card-content">
          {product.brand && <div className="brand">{product.brand}</div>}
          <h3>{product.name}</h3>
          <div className="price">₹{product.price.toLocaleString()}</div>
          <div className="rating">
            ⭐ {product.rating} ({product.reviews_count} reviews)
          </div>
        </div>
      </Link>
      <div className="product-card-actions">
        <button 
          onClick={handleAddToCart}
          disabled={adding}
          className="btn btn-secondary btn-sm"
        >
          {adding ? "⏳ Adding..." : "🛒 Add to Cart"}
        </button>
        <button 
          onClick={handleOrderNow}
          disabled={ordering}
          className="btn btn-primary btn-sm"
        >
          {ordering ? "⏳ Ordering..." : "⚡ Order Now"}
        </button>
      </div>
    </div>
  );
};

export default ProductCard;
