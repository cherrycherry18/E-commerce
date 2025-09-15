import React, { useEffect, useState } from "react";
import { useAuth } from "../context/AuthContext";
import { getOrders, cancelOrder } from "../services/orderService";

// Helper function to calculate delivery date
const getDeliveryDate = (orderDate) => {
  const order = new Date(orderDate);
  const delivery = new Date(order);
  delivery.setDate(delivery.getDate() + 3); // 3 days delivery
  return delivery;
};

// Helper function to get delivery status
const getDeliveryStatus = (orderDate) => {
  const now = new Date();
  const delivery = getDeliveryDate(orderDate);
  const diffTime = delivery - now;
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));
  
  if (diffDays <= 0) {
    return { status: "delivered", message: "Delivered", color: "green" };
  } else if (diffDays === 1) {
    return { status: "out-for-delivery", message: "Out for delivery", color: "orange" };
  } else {
    return { status: "shipped", message: `Arriving in ${diffDays} days`, color: "blue" };
  }
};

export default function Orders() {
  const { user } = useAuth();
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(false);
  const [cancelling, setCancelling] = useState(null);

  useEffect(() => {
    if (!user || !user.id) return;
    
    const fetchOrders = async () => {
      setLoading(true);
      try {
        const ordersData = await getOrders(user.id);
        setOrders(ordersData);
      } catch (error) {
        console.error("Failed to fetch orders:", error);
        setOrders([]);
      } finally {
        setLoading(false);
      }
    };

    fetchOrders();
  }, [user]);

  if (!user) {
    return (
      <div className="container">
        <div className="empty-state">
          <h3>Please login to view your orders</h3>
          <p>You need to be logged in to see your order history.</p>
        </div>
      </div>
    );
  }

  if (loading) {
    return (
      <div className="container">
        <div className="loading-container">
          <div className="loading"></div>
          <span className="loading-text">Loading orders...</span>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <h2>Your Orders</h2>
      
      {orders.length === 0 ? (
        <div className="empty-state">
          <h3>No orders yet</h3>
          <p>Start shopping to see your orders here!</p>
        </div>
      ) : (
        <div className="orders-list">
          {orders.map(order => {
            const deliveryStatus = getDeliveryStatus(order.created_at);
            const deliveryDate = getDeliveryDate(order.created_at);
            
            const canCancel = !["delivered", "cancelled"].includes(order.status);
            const onCancel = async () => {
              try {
                setCancelling(order.id);
                await cancelOrder(order.id);
                // Remove the order from the list after successful cancellation
                setOrders(prev => prev.filter(o => o.id !== order.id));
              } catch (e) {
                console.error("Cancel order failed", e);
                alert("Failed to cancel order");
              } finally {
                setCancelling(null);
              }
            };

            return (
              <div key={order.id} className="order-item">
                <div className="order-header">
                  <div className="order-id">Order #{order.id}</div>
                  <div className={`order-status ${order.status}`}>
                    {order.status.charAt(0).toUpperCase() + order.status.slice(1)}
                  </div>
                </div>
                
                <div className="order-details">
                  <div className="order-info">
                    <p><strong>📅 Order Date:</strong> {new Date(order.created_at).toLocaleString()}</p>
                    <p><strong>💰 Total Amount:</strong> ₹{order.total_amount.toLocaleString()}</p>
                  </div>
                  
                  <div className="delivery-info">
                    <div className="delivery-status">
                      <span className={`delivery-badge ${deliveryStatus.status}`} style={{ backgroundColor: deliveryStatus.color }}>
                        🚚 {deliveryStatus.message}
                      </span>
                    </div>
                    <p><strong>📦 Expected Delivery:</strong> {deliveryDate.toLocaleDateString()} at {deliveryDate.toLocaleTimeString()}</p>
                    <p><strong>📍 Tracking ID:</strong> TRK{order.id.toString().padStart(6, '0')}</p>
                  </div>
                </div>

                <div className="order-items">
                  <h4>📦 Items Ordered:</h4>
                  <div className="items-grid">
                    {order.items?.map((item, idx) => (
                      <div key={idx} className="order-item-detail">
                        <div className="item-info">
                          <span className="item-name">{item.product?.name || `Product ${item.product_id}`}</span>
                          <span className="item-quantity">Qty: {item.quantity}</span>
                        </div>
                        <span className="item-price">₹{item.price.toLocaleString()}</span>
                      </div>
                    ))}
                  </div>
                </div>

                <div className="order-actions" style={{ marginTop: "var(--spacing-md)", display: "flex", gap: "var(--spacing-sm)", justifyContent: "flex-end" }}>
                  <button
                    className="btn btn-outline"
                    onClick={onCancel}
                    disabled={!canCancel || cancelling === order.id}
                  >
                    {cancelling === order.id ? "Cancelling..." : canCancel ? "Cancel Order" : "Cannot Cancel"}
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
