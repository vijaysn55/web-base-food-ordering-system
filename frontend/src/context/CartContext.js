import React, { createContext, useReducer, useCallback, useMemo } from 'react';

export const CartContext = createContext();

const initialState = {
  items: []
};

const cartReducer = (state, action) => {
  switch (action.type) {
    case 'ADD_TO_CART': {
      const existingItem = state.items.find(item => item.food_id === action.payload.food_id);
      
      if (existingItem) {
        return {
          ...state,
          items: state.items.map(item =>
            item.food_id === action.payload.food_id
              ? { ...item, quantity: item.quantity + action.payload.quantity }
              : item
          )
        };
      }
      
      return {
        ...state,
        items: [...state.items, { ...action.payload, quantity: action.payload.quantity || 1 }]
      };
    }
    
    case 'UPDATE_QUANTITY': {
      if (action.payload.quantity <= 0) {
        return {
          ...state,
          items: state.items.filter(item => item.food_id !== action.payload.food_id)
        };
      }
      
      return {
        ...state,
        items: state.items.map(item =>
          item.food_id === action.payload.food_id
            ? { ...item, quantity: action.payload.quantity }
            : item
        )
      };
    }
    
    case 'REMOVE_FROM_CART':
      return {
        ...state,
        items: state.items.filter(item => item.food_id !== action.payload)
      };
    
    case 'CLEAR_CART':
      return initialState;
    
    default:
      return state;
  }
};

export const CartProvider = ({ children }) => {
  const [state, dispatch] = useReducer(cartReducer, initialState);

  const addToCart = useCallback((food) => {
    dispatch({
      type: 'ADD_TO_CART',
      payload: { ...food, quantity: 1 }
    });
  }, []);

  const updateQuantity = useCallback((foodId, quantity) => {
    dispatch({
      type: 'UPDATE_QUANTITY',
      payload: { food_id: foodId, quantity }
    });
  }, []);

  const removeFromCart = useCallback((foodId) => {
    dispatch({
      type: 'REMOVE_FROM_CART',
      payload: foodId
    });
  }, []);

  const clearCart = useCallback(() => {
    dispatch({ type: 'CLEAR_CART' });
  }, []);

  const value = useMemo(() => {
    const totalPrice = state.items.reduce(
      (sum, item) => sum + (Number(item.price) * item.quantity),
      0
    );
    const totalItems = state.items.reduce((sum, item) => sum + item.quantity, 0);

    return {
      items: state.items,
      totalPrice,
      totalItems,
      addToCart,
      updateQuantity,
      removeFromCart,
      clearCart
    };
  }, [state.items, addToCart, updateQuantity, removeFromCart, clearCart]);

  return (
    <CartContext.Provider value={value}>
      {children}
    </CartContext.Provider>
  );
};
