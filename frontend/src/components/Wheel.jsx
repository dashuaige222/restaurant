import React, { useState, useRef } from 'react';
import './Wheel.css';

const Wheel = ({ restaurants, onWheelStop }) => {
  const [isSpinning, setIsSpinning] = useState(false);
  const [rotation, setRotation] = useState(0);
  const wheelRef = useRef(null);

  const spinWheel = () => {
    if (isSpinning || restaurants.length === 0) return;

    setIsSpinning(true);

    // 随机旋转圈数 (3-5圈) + 随机角度
    const spins = 3 + Math.random() * 2;
    const randomAngle = Math.random() * 360;
    const totalRotation = spins * 360 + randomAngle;

    // 动画持续时间
    const duration = 4000; // 4秒

    // 使用 requestAnimationFrame 实现平滑动画
    const startTime = Date.now();
    const startRotation = rotation;

    const animate = () => {
      const elapsed = Date.now() - startTime;
      const progress = Math.min(elapsed / duration, 1);

      // 使用缓动函数（缓出）
      const easeOut = 1 - Math.pow(1 - progress, 3);
      const currentRotation = startRotation + totalRotation * easeOut;

      setRotation(currentRotation);

      if (progress < 1) {
        requestAnimationFrame(animate);
      } else {
        // 动画完成
        const normalizedRotation = currentRotation % 360;
        const selectedIndex = Math.floor(
          (restaurants.length - normalizedRotation / (360 / restaurants.length)) %
            restaurants.length
        );
        const selectedRestaurant = restaurants[selectedIndex];
        onWheelStop(selectedRestaurant);
        setIsSpinning(false);
      }
    };

    requestAnimationFrame(animate);
  };

  const getWheelSlices = () => {
    const slices = restaurants.map((restaurant, index) => {
      const anglePerSlice = 360 / restaurants.length;
      const startAngle = (anglePerSlice * index * Math.PI) / 180;
      const endAngle = (anglePerSlice * (index + 1) * Math.PI) / 180;

      const radius = 150;
      const x1 = 150 + radius * Math.cos(startAngle);
      const y1 = 150 + radius * Math.sin(startAngle);
      const x2 = 150 + radius * Math.cos(endAngle);
      const y2 = 150 + radius * Math.sin(endAngle);

      const largeArc = anglePerSlice > 180 ? 1 : 0;

      const pathData = [
        `M 150 150`,
        `L ${x1} ${y1}`,
        `A ${radius} ${radius} 0 ${largeArc} 1 ${x2} ${y2}`,
        'Z',
      ].join(' ');

      // 计算文字位置
      const textAngle = startAngle + (endAngle - startAngle) / 2;
      const textRadius = 100;
      const textX = 150 + textRadius * Math.cos(textAngle);
      const textY = 150 + textRadius * Math.sin(textAngle);
      const textRotation = (textAngle * 180) / Math.PI + 90;

      return (
        <g key={index}>
          <path
            d={pathData}
            fill={`hsl(${(index * 360) / restaurants.length}, 70%, 60%)`}
            stroke="white"
            strokeWidth="2"
          />
          <text
            x={textX}
            y={textY}
            textAnchor="middle"
            dy="0.3em"
            fill="white"
            fontSize="16"
            fontWeight="bold"
            transform={`rotate(${textRotation} ${textX} ${textY})`}
            pointerEvents="none"
          >
            {restaurant.name}
          </text>
        </g>
      );
    });

    return slices;
  };

  return (
    <div className="wheel-container">
      <div className="wheel-wrapper">
        <svg
          ref={wheelRef}
          className="wheel"
          style={{
            transform: `rotate(${rotation}deg)`,
          }}
          width="300"
          height="300"
          viewBox="0 0 300 300"
        >
          {getWheelSlices()}
          <circle cx="150" cy="150" r="20" fill="white" stroke="#667eea" strokeWidth="2" />
        </svg>

        <div className="wheel-pointer"></div>
      </div>

      <button
        onClick={spinWheel}
        disabled={isSpinning}
        className={`spin-button ${isSpinning ? 'spinning' : ''}`}
      >
        {isSpinning ? '旋转中...' : '开始转盘'}
      </button>
    </div>
  );
};

export default Wheel;