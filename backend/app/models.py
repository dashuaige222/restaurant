from app import db
from datetime import datetime

class Restaurant(db.Model):
    """餐厅模型"""
    __tablename__ = 'restaurants'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.String(500))
    image_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    dishes = db.relationship('Dish', backref='restaurant', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self, include_dishes=False):
        """转换为字典"""
        data = {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'image_url': self.image_url,
        }
        if include_dishes:
            data['dishes'] = [dish.to_dict() for dish in self.dishes]
        return data

class Dish(db.Model):
    """菜品模型"""
    __tablename__ = 'dishes'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(500))
    price = db.Column(db.Float, default=0.0)
    image1 = db.Column(db.String(500))  # 第一张图片
    image2 = db.Column(db.String(500))  # 第二张图片
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurants.id'), nullable=False)
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'image1': self.image1,
            'image2': self.image2,
            'restaurant_id': self.restaurant_id,
        }