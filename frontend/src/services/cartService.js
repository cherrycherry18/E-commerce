// src/services/cartService.js
import api from "./api";

export const addToCart = async (userId, item) => {
  const res = await api.post(`/cart/add?user_id=${userId}`, item);
  return res.data;
};

export const getCart = async (userId) => {
  const res = await api.get(`/cart/${userId}`);
  return res.data;
};

export const updateCartItemQuantity = async (userId, productId, quantity) => {
  const res = await api.put(`/cart/${userId}/update?product_id=${productId}&quantity=${quantity}`);
  return res.data;
};

export const removeFromCart = async (userId, productId) => {
  const res = await api.delete(`/cart/${userId}/remove/${productId}`);
  return res.data;
};

export const clearCart = async (userId) => {
  const res = await api.delete(`/cart/${userId}/clear`);
  return res.data;
};
