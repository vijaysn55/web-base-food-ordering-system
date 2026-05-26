import React, { useContext } from 'react';
import { CartContext } from '../context/CartContext';
import '../styles/FoodCard.css';

const categoryImages = {
  Burgers: '/images/food/burger.svg',
  Chinese: '/images/food/chinese.svg',
  Indian: '/images/food/indian.svg',
  Noodles: '/images/food/noodles.svg',
  Pizza: '/images/food/pizza.svg'
};

function FoodCard({ food }) {
  const { addToCart } = useContext(CartContext);

  const placeholderUrl = encodeURI(
    `data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='250' height='200'%3E%3Crect width='250' height='200' fill='%23ecf0f1'/%3E%3Ctext x='50%25' y='50%25' dominant-baseline='middle' text-anchor='middle' font-family='Arial, Helvetica, sans-serif' font-size='18' fill='%23333333'%3E${food.name}%3C/text%3E%3C/svg%3E`
  );

  const hasPlaceholderImage = !food.image_url || food.image_url.includes('via.placeholder.com');
  const imageUrl = hasPlaceholderImage
    ? categoryImages[food.category] || placeholderUrl
    : food.image_url;

  const handleImageError = (event) => {
    if (event.currentTarget.src !== placeholderUrl) {
      event.currentTarget.src = placeholderUrl;
    }
  };

  const handleAddToCart = () => {
    addToCart(food);
    alert('Added to cart!');
  };

  return (
    <div className="food-card">
      <div className="food-image-container">
        <img 
          src={imageUrl}
          alt={food.name}
          className="food-image"
          onError={handleImageError}
        />
      </div>
      <div className="food-info">
        <h3 className="food-name">{food.name}</h3>
        <p className="food-category">Category: {food.category}</p>
        <p className="food-description">{food.description}</p>
        <div className="food-footer">
          <span className="food-price">₹{food.price}</span>
          <button 
            className="btn-add-to-cart"
            onClick={handleAddToCart}
          >
            Add to Cart
          </button>
        </div>
      </div>
    </div>
  );
}

export default FoodCard;
