import React, { useContext, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { CartContext } from '../context/CartContext';
import { AuthContext } from '../context/AuthContext';
import axios from 'axios';
import '../styles/Cart.css';

function Cart() {
  const { items, totalPrice, updateQuantity, removeFromCart, clearCart } = useContext(CartContext);
  const { isAuthenticated, logout } = useContext(AuthContext);
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleQuantityChange = (foodId, quantity) => {
    if (quantity > 0) {
      updateQuantity(foodId, quantity);
    }
  };

  const handleRemoveItem = (foodId) => {
    removeFromCart(foodId);
  };

  const handlePlaceOrder = async () => {
    if (!isAuthenticated) {
      alert('Please login to place an order');
      navigate('/login');
      return;
    }

    if (items.length === 0) {
      alert('Cart is empty');
      return;
    }

    try {
      setLoading(true);
      setError(null);

      // Prepare order data
      const orderData = {
        items: items.map(item => ({
          food_id: item.food_id,
          quantity: item.quantity,
          price: item.price
        })),
        total_amount: totalPrice
      };

      // Create order
      const response = await axios.post(
        'http://localhost:5000/api/orders',
        orderData,
        {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('token')}`
          }
        }
      );

      // Clear cart and navigate to confirmation
      clearCart();
      navigate(`/order-confirmation/${response.data.order_id}`);
    } catch (err) {
      if (err.response?.status === 401) {
        logout();
        setError('Your session expired. Please login again to place your order.');
        navigate('/login');
        return;
      }

      setError(err.response?.data?.message || 'Failed to place order');
    } finally {
      setLoading(false);
    }
  };

  if (items.length === 0) {
    return (
      <div className="cart-page">
        <h1>Shopping Cart</h1>
        <div className="empty-cart">
          <p>Your cart is empty</p>
          <button onClick={() => navigate('/menu')} className="btn btn-primary">
            Continue Shopping
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="cart-page">
      <h1>Shopping Cart</h1>
      
      {error && <div className="error-message">{error}</div>}

      <div className="cart-container">
        <div className="cart-items">
          <table className="cart-table">
            <thead>
              <tr>
                <th>Food Item</th>
                <th>Price</th>
                <th>Quantity</th>
                <th>Total</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {items.map(item => (
                <tr key={item.food_id}>
                  <td>{item.name}</td>
                  <td>₹{item.price}</td>
                  <td>
                    <input
                      type="number"
                      min="1"
                      value={item.quantity}
                      onChange={(e) => handleQuantityChange(item.food_id, parseInt(e.target.value))}
                      className="quantity-input"
                    />
                  </td>
                  <td>₹{(item.price * item.quantity).toFixed(2)}</td>
                  <td>
                    <button
                      onClick={() => handleRemoveItem(item.food_id)}
                      className="btn btn-remove"
                    >
                      Remove
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="cart-summary">
          <h2>Order Summary</h2>
          <div className="summary-item">
            <span>Total Items:</span>
            <span>{items.reduce((sum, item) => sum + item.quantity, 0)}</span>
          </div>
          <div className="summary-item">
            <span>Subtotal:</span>
            <span>₹{totalPrice.toFixed(2)}</span>
          </div>
          <div className="summary-item">
            <span>Delivery Fee:</span>
            <span>₹50</span>
          </div>
          <div className="summary-item total">
            <span>Total Amount:</span>
            <span>₹{(totalPrice + 50).toFixed(2)}</span>
          </div>

          <button
            onClick={handlePlaceOrder}
            disabled={loading}
            className="btn btn-primary btn-block"
          >
            {loading ? 'Placing Order...' : 'Place Order'}
          </button>

          <button
            onClick={() => navigate('/menu')}
            className="btn btn-secondary btn-block"
          >
            Continue Shopping
          </button>
        </div>
      </div>
    </div>
  );
}

export default Cart;
