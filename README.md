# FastAPI Educational Template

A comprehensive FastAPI template demonstrating all HTTP methods for learning API development fundamentals.

## 🚀 Quick Start

### 1. Set Up Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv fastapi-env

# Activate virtual environment
# On Windows:
fastapi-env\Scripts\activate
# On macOS/Linux:
source fastapi-env/bin/activate

# Your terminal should now show (fastapi-env) prefix
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
uvicorn main:app --reload
```

### Alternative: Use the Startup Script
```bash
# This will automatically handle dependencies and start the server
python start.py
```

### 4. Access the API
- **API Documentation (Swagger)**: http://localhost:8000/docs
- **Alternative Documentation (ReDoc)**: http://localhost:8000/redoc
- **API Base URL**: http://localhost:8000

## 📚 HTTP Methods Demonstrated

### GET Methods
- `GET /` - Root endpoint (welcome message)
- `GET /health` - Health check
- `GET /items` - Get all items with pagination and search
- `GET /items/{item_id}` - Get specific item by ID

### POST Methods
- `POST /items` - Create a new item
- `POST /items/bulk` - Create multiple items

### PUT Methods
- `PUT /items/{item_id}` - Complete update of an item

### PATCH Methods
- `PATCH /items/{item_id}` - Partial update of an item

### DELETE Methods
- `DELETE /items/{item_id}` - Delete specific item
- `DELETE /items` - Delete all items (⚠️ dangerous)

### HEAD Methods
- `HEAD /items/{item_id}` - Check if item exists (no body returned)

### OPTIONS Methods
- `OPTIONS /items` - Get allowed methods for items collection
- `OPTIONS /items/{item_id}` - Get allowed methods for specific item

## 🧪 Educational Features

### Query Parameters Demo
- `GET /demo/query-params` - Demonstrates different types of query parameters
  - Required parameters
  - Optional parameters with defaults
  - Number validation
  - List parameters

### Status Codes Demo
- `GET /demo/status-codes?code=404` - Returns different HTTP status codes for learning

## 🔧 Key Learning Concepts

### 1. Request/Response Models
The template uses Pydantic models for:
- Input validation
- Response serialization
- API documentation generation
- Type safety

### 2. Path Parameters
```python
@app.get("/items/{item_id}")
async def get_item(item_id: int = Path(..., gt=0)):
```

### 3. Query Parameters
```python
@app.get("/items")
async def get_all_items(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
```

### 4. Request Body
```python
@app.post("/items")
async def create_item(item: ItemCreate):
```

### 5. Error Handling
```python
if item_id not in items_db:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Item with id {item_id} not found"
    )
```

### 6. Response Models
```python
@app.get("/items", response_model=List[ItemResponse])
async def get_all_items():
```

## 📝 Example API Calls

### Using cURL

#### GET - Retrieve all items
```bash
curl -X GET "http://localhost:8000/items"
```

#### POST - Create a new item
```bash
curl -X POST "http://localhost:8000/items" \
  -H "Content-Type: application/json" \
  -d '{"name": "New Item", "description": "A test item", "price": 39.99}'
```

#### PUT - Update an item
```bash
curl -X PUT "http://localhost:8000/items/1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Item", "description": "Updated description", "price": 49.99}'
```

#### PATCH - Partially update an item
```bash
curl -X PATCH "http://localhost:8000/items/1" \
  -H "Content-Type: application/json" \
  -d '{"price": 59.99}'
```

#### DELETE - Delete an item
```bash
curl -X DELETE "http://localhost:8000/items/1"
```

### Using Python requests
```python
import requests

# GET
response = requests.get("http://localhost:8000/items")
print(response.json())

# POST
data = {"name": "Python Item", "description": "Created with Python", "price": 25.99}
response = requests.post("http://localhost:8000/items", json=data)
print(response.json())

# PUT
updated_data = {"name": "Updated Python Item", "description": "Updated with Python", "price": 35.99}
response = requests.put("http://localhost:8000/items/1", json=updated_data)
print(response.json())

# PATCH
partial_data = {"price": 29.99}
response = requests.patch("http://localhost:8000/items/1", json=partial_data)
print(response.json())

# DELETE
response = requests.delete("http://localhost:8000/items/1")
print(response.json())
```

## 🎯 Next Steps for Learning

1. **Add Authentication**: Implement JWT or API key authentication
2. **Database Integration**: Replace in-memory storage with SQLAlchemy + PostgreSQL/SQLite
3. **Testing**: Add unit tests and integration tests using pytest
4. **Logging**: Implement structured logging
5. **Configuration**: Add environment-based configuration
6. **Middleware**: Add CORS, rate limiting, request logging
7. **Background Tasks**: Implement Celery or FastAPI BackgroundTasks
8. **File Operations**: Add file upload/download endpoints
9. **WebSockets**: Add real-time communication features
10. **API Versioning**: Implement API versioning strategies

## 🛠️ Development Tips

- **Always use a virtual environment** to avoid dependency conflicts
- Use the interactive API docs at `/docs` for testing
- Enable auto-reload during development with `--reload` flag
- Check the `/redoc` endpoint for alternative documentation
- Monitor the console output for request logs and errors
- Use type hints consistently for better IDE support and documentation
- **Deactivate virtual environment** when done: `deactivate`

### Virtual Environment Benefits
- **Isolation**: Keep project dependencies separate from system Python
- **Version Control**: Each project can use different package versions
- **Clean Dependencies**: Easy to see exactly what packages your project needs
- **Deployment**: Virtual environments make deployment more predictable

## 📖 Additional Resources

- [FastAPI Official Documentation](https://fastapi.tiangolo.com/)
- [Pydantic Documentation](https://pydantic-docs.helpmanual.io/)
- [HTTP Status Codes](https://httpstatuses.com/)
- [REST API Design Best Practices](https://restfulapi.net/)