import React, { useContext, useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import axios from 'axios';
import FoodCard from '../components/FoodCard';
import { CartContext } from '../context/CartContext';
import '../styles/Menu.css';

function Menu() {
  const { totalItems } = useContext(CartContext);
  const [foods, setFoods] = useState([]);
  const [filteredFoods, setFilteredFoods] = useState([]);
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [searchTerm, setSearchTerm] = useState('');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Fetch all foods
  useEffect(() => {
    const fetchFoods = async () => {
      try {
        setLoading(true);
        const response = await axios.get('http://localhost:5000/api/foods');
        setFoods(response.data);
        
        // Extract unique categories
        const uniqueCategories = ['All', ...new Set(response.data.map(food => food.category))];
        setCategories(uniqueCategories);
        
        setFilteredFoods(response.data);
      } catch (err) {
        setError('Failed to fetch foods');
        console.error(err);
      } finally {
        setLoading(false);
      }
    };

    fetchFoods();
  }, []);

  // Filter foods based on category and search term
  useEffect(() => {
    let filtered = foods;

    // Filter by category
    if (selectedCategory !== 'All') {
      filtered = filtered.filter(food => food.category === selectedCategory);
    }

    // Filter by search term
    if (searchTerm) {
      filtered = filtered.filter(food =>
        food.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        food.description.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    setFilteredFoods(filtered);
  }, [selectedCategory, searchTerm, foods]);

  if (loading) return <div className="loading">Loading menu...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="menu-page">
      <div className="menu-header">
        <h1>Our Menu</h1>
        <p>Choose from our wide variety of delicious foods</p>
      </div>

      <div className="menu-controls">
        <div className="menu-actions">
          <Link to="/cart" className="view-cart-btn">
            View Cart
            {totalItems > 0 && <span className="view-cart-count">{totalItems}</span>}
          </Link>
        </div>

        <input
          type="text"
          placeholder="Search for food..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="search-input"
        />

        <div className="category-filter">
          <h3>Filter by Category:</h3>
          <div className="category-buttons">
            {categories.map(category => (
              <button
                key={category}
                className={`category-btn ${selectedCategory === category ? 'active' : ''}`}
                onClick={() => setSelectedCategory(category)}
              >
                {category}
              </button>
            ))}
          </div>
        </div>
      </div>

      {filteredFoods.length === 0 ? (
        <div className="no-results">
          <p>No foods found matching your search criteria</p>
        </div>
      ) : (
        <div className="foods-grid">
          {filteredFoods.map(food => (
            <FoodCard key={food.food_id} food={food} />
          ))}
        </div>
      )}
    </div>
  );
}

export default Menu;
