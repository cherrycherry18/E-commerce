import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { getProductById } from "../services/productService";
import { useCart } from "../context/CartContext";
import { useAuth } from "../context/AuthContext";
import { placeOrder } from "../services/orderService";

const ProductDetail = () => {
  const { id } = useParams();
  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [ordering, setOrdering] = useState(false);
  const { addItem } = useCart();
  const { user } = useAuth();

  useEffect(() => {
    const fetchProduct = async () => {
      try {
        setLoading(true);
        const data = await getProductById(id);
        setProduct(data);
        setLoading(false);
      } catch (err) {
        console.error("Failed to fetch product", err);
        setLoading(false);
      }
    };
    fetchProduct();
  }, [id]);

  const handleAddToCart = async () => {
    if (product) {
      try {
        await addItem(product, 1);
        alert("Product added to cart!");
      } catch (error) {
        console.error("Failed to add to cart:", error);
        alert("Failed to add product to cart");
      }
    }
  };

  const handleOrderNow = async () => {
    if (!user) {
      alert("Please login to place an order");
      return;
    }

    if (!product) return;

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

  if (loading) {
    return (
      <div className="container">
        <div className="loading-container">
          <div className="loading"></div>
          <span className="loading-text">Loading product...</span>
        </div>
      </div>
    );
  }

  if (!product) {
    return (
      <div className="container">
        <div className="empty-state">
          <h3>Product not found</h3>
          <p>The product you're looking for doesn't exist.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div className="product-detail">
        <div className="product-detail-image">
          <img src={product.image_url} alt={product.name} />
        </div>
        <div className="product-detail-info">
          <h1>{product.name}</h1>
          {product.brand && <p className="brand">Brand: {product.brand}</p>}
          <div className="price">₹{product.price.toLocaleString()}</div>
          <div className="rating">
            ⭐ {product.rating} ({product.reviews_count} reviews)
          </div>
          {product.description && (
            <div className="description">{product.description}</div>
          )}

          <div className="product-specs">
            <h3>Product Details</h3>
            <div className="spec-item">
              <span className="spec-label">Category:</span>
              <span className="spec-value">{product.category}</span>
            </div>
            <div className="spec-item">
              <span className="spec-label">Stock:</span>
              <span className="spec-value">{product.stock} units</span>
            </div>
            {product.brand && (
              <div className="spec-item">
                <span className="spec-label">Brand:</span>
                <span className="spec-value">{product.brand}</span>
              </div>
            )}
          </div>

          <div className="product-actions" style={{ marginTop: 'var(--spacing-lg)' }}>
            <button 
              onClick={handleAddToCart}
              className="btn btn-secondary"
              style={{ marginRight: 'var(--spacing-md)' }}
            >
              🛒 Add to Cart
            </button>
            <button 
              onClick={handleOrderNow}
              disabled={ordering}
              className="btn btn-primary"
            >
              {ordering ? "⏳ Ordering..." : "⚡ Order Now"}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ProductDetail;
