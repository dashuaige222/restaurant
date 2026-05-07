# 餐厅转盘 API 文档

## 基础信息

- **基础 URL**: `http://localhost:5000/api`
- **响应格式**: JSON

## API 端点

### 1. 获取所有餐厅

```
GET /restaurants
```

**响应示例**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": [
    {
      "id": 1,
      "name": "川菜馆",
      "description": "正宗四川菜",
      "image_url": null
    }
  ]
}
```

### 2. 获取单个餐厅及其菜品

```
GET /restaurants/<restaurant_id>
```

**参数**:
- `restaurant_id` (integer): 餐厅 ID

**响应示例**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1,
    "name": "川菜馆",
    "description": "正宗四川菜",
    "image_url": null,
    "dishes": [
      {
        "id": 1,
        "name": "宫保鸡丁",
        "description": "川菜馆的特色宫保鸡丁",
        "price": 28.0,
        "image1": "https://via.placeholder.com/300x200?text=宫保鸡丁1",
        "image2": "https://via.placeholder.com/300x200?text=宫保鸡丁2",
        "restaurant_id": 1
      }
    ]
  }
}
```

### 3. 获取餐厅的菜品列表

```
GET /restaurants/<restaurant_id>/dishes
```

**参数**:
- `restaurant_id` (integer): 餐厅 ID

**响应示例**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "restaurant": {
      "id": 1,
      "name": "川菜馆",
      "description": "正宗四川菜",
      "image_url": null
    },
    "dishes": [
      {
        "id": 1,
        "name": "宫保鸡丁",
        "description": "川菜馆的特色宫保鸡丁",
        "price": 28.0,
        "image1": "https://via.placeholder.com/300x200?text=宫保鸡丁1",
        "image2": "https://via.placeholder.com/300x200?text=宫保鸡丁2",
        "restaurant_id": 1
      }
    ]
  }
}
```

### 4. 获取单个菜品

```
GET /dishes/<dish_id>
```

**参数**:
- `dish_id` (integer): 菜品 ID

**响应示例**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1,
    "name": "宫保鸡丁",
    "description": "川菜馆的特色宫保鸡丁",
    "price": 28.0,
    "image1": "https://via.placeholder.com/300x200?text=宫保鸡丁1",
    "image2": "https://via.placeholder.com/300x200?text=宫保鸡丁2",
    "restaurant_id": 1
  }
}
```

### 5. 随机获取一个餐厅

```
GET /random-restaurant
```

**响应示例**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1,
    "name": "川菜馆",
    "description": "正宗四川菜",
    "image_url": null,
    "dishes": [...]
  }
}
```

### 6. 健康检查

```
GET /health
```

**响应示例**:
```json
{
  "code": 200,
  "message": "OK",
  "status": "healthy"
}
```

## 数据模型

### Restaurant (餐厅)

| 字段 | 类型 | 描述 |
|------|------|------|
| id | Integer | 餐厅 ID |
| name | String | 餐厅名称 |
| description | String | 餐厅描述 |
| image_url | String | 餐厅图片 URL |
| created_at | DateTime | 创建时间 |

### Dish (菜品)

| 字段 | 类型 | 描述 |
|------|------|------|
| id | Integer | 菜品 ID |
| name | String | 菜品名称 |
| description | String | 菜品描述 |
| price | Float | 菜品价格 |
| image1 | String | 第一张图片 URL |
| image2 | String | 第二张图片 URL |
| restaurant_id | Integer | 所属餐厅 ID |
| created_at | DateTime | 创建时间 |
