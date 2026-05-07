import React, { useState, useEffect } from 'react';
import axios from 'axios';
import Wheel from './components/Wheel';
import './App.css';

function App() {
  const [restaurants, setRestaurants] = useState([]);
  const [selectedRestaurant, setSelectedRestaurant] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchRestaurants();
  }, []);

  const fetchRestaurants = async () => {
    try {
      setLoading(true);
      const response = await axios.get('/api/restaurants');
      setRestaurants(response.data.data);
      setError(null);
    } catch (err) {
      console.error('获取餐厅失败:', err);
      setError('获取餐厅数据失败，请稍后重试');
    } finally {
      setLoading(false);
    }
  };

  const handleWheelStop = (restaurant) => {
    setSelectedRestaurant(restaurant);
  };

  if (loading) {
    return (
      <div className="container">
        <div className="loading">加载中...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="container">
        <div className="error">{error}</div>
        <button onClick={fetchRestaurants} className="retry-btn">
          重试
        </button>
      </div>
    );
  }

  return (
    <div className="app">
      <div className="container">
        <h1 className="title">🎡 今晚吃什么</h1>
        <p className="subtitle">转动转盘，让我们为你决定今晚的晚餐</p>

        <div className="main-content">
          <Wheel restaurants={restaurants} onWheelStop={handleWheelStop} />
        </div>

        {selectedRestaurant && (
          <div className="result-section">
            <h2>🎉 恭喜！</h2>
            <div className="result-card">
              <div className="restaurant-name">{selectedRestaurant.name}</div>
              <div className="restaurant-description">{selectedRestaurant.description}</div>
              <button
                onClick={() => setSelectedRestaurant(null)}
                className="close-btn"
              >
                ✕
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;