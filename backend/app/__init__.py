from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from config import config

db = SQLAlchemy()

def create_app(config_name='development'):
    """应用工厂函数"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # 初始化扩展
    db.init_app(app)
    CORS(app)
    
    # 注册蓝图
    from app.routes import api_bp
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # 创建数据库表
    with app.app_context():
        db.create_all()
        # 初始化示例数据
        init_sample_data()
    
    return app

def init_sample_data():
    """初始化示例数据"""
    from app.models import Restaurant, Dish
    
    # 检查是否已有数据
    if Restaurant.query.first():
        return
    
    # 创建示例餐厅
    restaurants_data = [
        {'name': '川菜馆', 'description': '正宗四川菜'},
        {'name': '粤菜楼', 'description': '广东粤菜'},
        {'name': '日料店', 'description': '日本料理'},
        {'name': '火锅城', 'description': '火锅自助'},
        {'name': '烤肉坊', 'description': '韩式烤肉'},
        {'name': '面馆', 'description': '各式面食'},
    ]
    
    dishes_names = [
        '宫保鸡丁', '麻婆豆腐', '回锅肉', '鱼香肉丝', '蚂蚁上树',
        '口水鸡', '夫妻肺片', '水煮鱼', '干煸豆角', '青椒肉丝',
        '番茄鸡蛋', '地三鲜', '酸辣汤', '炒米粉', '糖醋排骨'
    ]
    
    for restaurant_data in restaurants_data:
        restaurant = Restaurant(**restaurant_data)
        db.session.add(restaurant)
        db.session.commit()
        
        # 为每个餐厅添加15个菜品
        for i, dish_name in enumerate(dishes_names):
            dish = Dish(
                name=dish_name,
                description=f'{restaurant.name}的特色{dish_name}',
                price=round(10 + i * 2.5, 2),
                image1=f'https://via.placeholder.com/300x200?text={dish_name}1',
                image2=f'https://via.placeholder.com/300x200?text={dish_name}2',
                restaurant_id=restaurant.id
            )
            db.session.add(dish)
    
    db.session.commit()