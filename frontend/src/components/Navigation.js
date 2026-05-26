import React, { useContext } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { AuthContext } from '../context/AuthContext';
import { CartContext } from '../context/CartContext';
import '../styles/Navigation.css';

function Navigation() {
  const { user, logout, isAuthenticated, isAdmin } = useContext(AuthContext);
  const { totalItems } = useContext(CartContext);
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <nav className="navbar">
      <div className="nav-container">
        <Link to="/" className="navbar-logo">
          Food Ordering System
        </Link>

        <ul className="nav-menu">
          <li className="nav-item">
            <Link to="/" className="nav-link">
              Home
            </Link>
          </li>
          <li className="nav-item">
            <Link to="/menu" className="nav-link">
              Menu
            </Link>
          </li>
          <li className="nav-item">
            <Link to="/cart" className="nav-link cart-link">
              Cart {totalItems > 0 && <span className="cart-badge">{totalItems}</span>}
            </Link>
          </li>

          {isAuthenticated && (
            <>
              <li className="nav-item">
                <Link to="/orders" className="nav-link">
                  My Orders
                </Link>
              </li>

              {isAdmin && (
                <li className="nav-item">
                  <Link to="/admin" className="nav-link admin-link">
                    Admin Dashboard
                  </Link>
                </li>
              )}
            </>
          )}

          {isAuthenticated ? (
            <li className="nav-item">
              <div className="auth-section">
                <span className="user-name">Hi, {user?.name}</span>
                <button onClick={handleLogout} className="nav-link logout-btn">
                  Logout
                </button>
              </div>
            </li>
          ) : (
            <>
              <li className="nav-item">
                <Link to="/login" className="nav-link">
                  Login
                </Link>
              </li>
              <li className="nav-item">
                <Link to="/register" className="nav-link register-link">
                  Register
                </Link>
              </li>
            </>
          )}
        </ul>
      </div>
    </nav>
  );
}

export default Navigation;
