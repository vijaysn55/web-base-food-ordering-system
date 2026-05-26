import React, { useContext } from 'react';
import { useParams, Link } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';
import '../styles/OrderConfirmation.css';

function OrderConfirmation() {
  const { orderId } = useParams();
  const { user } = useContext(AuthContext);
  const deliveryAddress = user?.address || 'Address not available';

  return (
    <div className="confirmation-page">
      <div className="confirmation-container">
        <div className="success-icon">✓</div>
        <h1>Order Confirmed!</h1>
        <p>Your order has been successfully placed.</p>
        
        <div className="order-info">
          <div className="info-item">
            <label>Order ID:</label>
            <span>{orderId}</span>
          </div>
          <div className="info-item">
            <label>Status:</label>
            <span className="status-pending">Pending</span>
          </div>
          <div className="info-item">
            <label>Estimated Delivery:</label>
            <span>30-45 minutes</span>
          </div>
          <div className="info-item address-item">
            <label>Delivery Address:</label>
            <span>{deliveryAddress}</span>
          </div>
        </div>

        <div className="confirmation-message">
          <p>Your order will be prepared and delivered to your address shortly.</p>
          <p>You can track your order status in "My Orders" section.</p>
        </div>

        <div className="action-buttons">
          <Link to="/orders" className="btn btn-primary">
            View My Orders
          </Link>
          <Link to="/menu" className="btn btn-secondary">
            Continue Shopping
          </Link>
        </div>
      </div>
    </div>
  );
}

export default OrderConfirmation;
