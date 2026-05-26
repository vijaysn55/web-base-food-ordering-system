import React from 'react';
import { Link } from 'react-router-dom';
import '../styles/Home.css';

function Home() {
  return (
    <div className="home-page">
      <section className="hero-section">
        <div className="hero-content">
          <h1>Welcome to Food Ordering System</h1>
          <p>Order your favorite food online and get it delivered to your doorstep</p>
          <Link to="/menu" className="btn btn-primary btn-large">
            Start Ordering
          </Link>
        </div>
      </section>

      <section className="features-section">
        <h2>Why Order With Us?</h2>
        <div className="features-grid">
          <div className="feature-card">
            <span className="feature-icon">⚡</span>
            <h3>Fast Delivery</h3>
            <p>Get your food delivered within 30-45 minutes</p>
          </div>
          <div className="feature-card">
            <span className="feature-icon">💰</span>
            <h3>Great Prices</h3>
            <p>Affordable prices with regular discounts and offers</p>
          </div>
          <div className="feature-card">
            <span className="feature-icon">🔒</span>
            <h3>Secure Payment</h3>
            <p>Multiple payment options with secure checkout</p>
          </div>
          <div className="feature-card">
            <span className="feature-icon">👨‍🍳</span>
            <h3>Quality Food</h3>
            <p>Fresh and delicious food prepared with care</p>
          </div>
        </div>
      </section>

      <section className="categories-section">
        <h2>Popular Categories</h2>
        <div className="categories-grid">
          <div className="category-card">
            <span className="category-icon">🍕</span>
            <h3>Pizza</h3>
          </div>
          <div className="category-card">
            <span className="category-icon">🍔</span>
            <h3>Burgers</h3>
          </div>
          <div className="category-card">
            <span className="category-icon">🍜</span>
            <h3>Noodles</h3>
          </div>
          <div className="category-card">
            <span className="category-icon">🍱</span>
            <h3>Chinese</h3>
          </div>
        </div>
      </section>

      <section className="cta-section">
        <h2>Ready to Order?</h2>
        <p>Browse through our delicious menu and place your order now!</p>
        <Link to="/menu" className="btn btn-primary">
          View Menu
        </Link>
      </section>
    </div>
  );
}

export default Home;
