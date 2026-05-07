from flask import Blueprint, jsonify, request
from app import db
from app.models import Restaurant, Dish
import random

api_bp = Blueprint('api', __name__)

@api_bp.route('/restaurants', methods=['GET'])
def get_restaurants():
    """获取所有餐厅"""
    restaurants = Restaurant.query.all()
    return jsonify({
        'code': 200,
        'message': '获取成功',
        'data': [r.to_dict() for r in restaurants]
    })

@api_bp.route('/restaurants/<int:restaurant_id>', methods=['GET'])
def get_restaurant(restaurant_id):
    """获取单个餐厅及其所有菜品"""
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    return jsonify({
        'code': 200,
        'message': '获取成功',
        'data': restaurant.to_dict(include_dishes=True)
    })

@api_bp.route('/restaurants/<int:restaurant_id>/dishes', methods=['GET'])
def get_restaurant_dishes(restaurant_id):
    """获取餐厅的所有菜品"""
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    dishes = Dish.query.filter_by(restaurant_id=restaurant_id).all()
    return jsonify({
        'code': 200,
        'message': '获取成功',
        'data': {
            'restaurant': restaurant.to_dict(),
            'dishes': [d.to_dict() for d in dishes]
        }
    })

@api_bp.route('/dishes/<int:dish_id>', methods=['GET'])
def get_dish(dish_id):
    """获取单个菜品"""
    dish = Dish.query.get_or_404(dish_id)
    return jsonify({
        'code': 200,
        'message': '获取成功',
        'data': dish.to_dict()
    })

@api_bp.route('/random-restaurant', methods=['GET'])
def get_random_restaurant():
    """随机获取一个餐厅"""
    restaurants = Restaurant.query.all()
    if not restaurants:
        return jsonify({
            'code': 404,
            'message': '没有可用的餐厅'
        }), 404
    
    restaurant = random.choice(restaurants)
    return jsonify({
        'code': 200,
        'message': '获取成功',
        'data': restaurant.to_dict(include_dishes=True)
    })

@api_bp.route('/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({
        'code': 200,
        'message': 'OK',
        'status': 'healthy'
    })