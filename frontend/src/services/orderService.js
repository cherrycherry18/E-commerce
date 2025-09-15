// src/services/orderService.js
import api from "./api";

export const placeOrder = async (userId, orderData) => {
  const res = await api.post(`/orders/?user_id=${userId}`, orderData);
  return res.data;
};

export const getOrders = async (userId) => {
  const res = await api.get(`/orders/${userId}`);
  return res.data;
};

export const getOrder = async (orderId) => {
  // Currently unused; keep for future detail view if needed
  const res = await api.get(`/orders/order/${orderId}`);
  return res.data;
};

export const cancelOrder = async (orderId) => {
  const res = await api.post(`/orders/${orderId}/cancel`);
  return res.data;
};
