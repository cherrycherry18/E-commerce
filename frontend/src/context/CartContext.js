// src/context/CartContext.js
import React, { createContext, useState, useContext, useEffect } from "react";
import * as cartService from "../services/cartService";
import { useAuth } from "./AuthContext";

const CartContext = createContext();

export const CartProvider = ({ children }) => {
  const { user } = useAuth();
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (user && user.id) {
      loadCart();
    } else {
      setItems([]);
    }
  }, [user]);

  const loadCart = async () => {
    if (!user?.id) return;
    
    setLoading(true);
    try {
      const cartItems = await cartService.getCart(user.id);
      setItems(cartItems);
    } catch (error) {
      console.error("Failed to load cart:", error);
      setItems([]);
    } finally {
      setLoading(false);
    }
  };

  const addItem = async (product, quantity = 1) => {
    if (!user?.id) {
      alert("Please login to add items to cart");
      return;
    }

    try {
      await cartService.addToCart(user.id, {
        product_id: product.id,
        quantity: quantity
      });
      await loadCart();
    } catch (error) {
      console.error("Failed to add item to cart:", error);
      throw error;
    }
  };

  const updateQuantity = async (productId, quantity) => {
    if (!user?.id) return;

    try {
      await cartService.updateCartItemQuantity(user.id, productId, quantity);
      await loadCart();
    } catch (error) {
      console.error("Failed to update cart item:", error);
      throw error;
    }
  };

  const removeItem = async (productId) => {
    if (!user?.id) return;

    try {
      await cartService.removeFromCart(user.id, productId);
      await loadCart();
    } catch (error) {
      console.error("Failed to remove item from cart:", error);
      throw error;
    }
  };

  const clearCart = async () => {
    if (!user?.id) return;

    try {
      await cartService.clearCart(user.id);
      setItems([]);
    } catch (error) {
      console.error("Failed to clear cart:", error);
      throw error;
    }
  };

  const getTotalItems = () => {
    return items.reduce((total, item) => total + item.quantity, 0);
  };

  const getTotalPrice = () => {
    return items.reduce((total, item) => {
      return total + (item.product?.price || 0) * item.quantity;
    }, 0);
  };

  return (
    <CartContext.Provider value={{ 
      items, 
      loading,
      addItem, 
      updateQuantity,
      removeItem, 
      clearCart, 
      loadCart,
      getTotalItems,
      getTotalPrice
    }}>
      {children}
    </CartContext.Provider>
  );
};

export const useCart = () => useContext(CartContext);
