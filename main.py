"""
FastAPI Educational Template - All HTTP Methods Demo
===================================================

This template demonstrates all HTTP methods using FastAPI.
Perfect for learning API development fundamentals.

To run:
    uvicorn main:app --reload

To view docs:
    http://localhost:8000/docs (Swagger UI)
    http://localhost:8000/redoc (ReDoc)
"""

from fastapi import FastAPI, HTTPException, status, Query, Path, Body
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime

# Initialize FastAPI app
app = FastAPI(
    title="FastAPI Educational Template",
    description="A comprehensive template demonstrating all HTTP methods",
    version="1.0.0"
)

# In-memory storage for demo purposes (use database in production)
items_db: Dict[int, Dict[str, Any]] = {
    1: {"id": 1, "name": "Sample Item", "description": "This is a sample item", "price": 29.99, "created_at": "2024-01-01T00:00:00"},
    2: {"id": 2, "name": "Another Item", "description": "Another sample item", "price": 19.99, "created_at": "2024-01-02T00:00:00"}
}

# Counter for generating new IDs
next_id = 3


# ===============================
# DATA MODELS (Pydantic schemas)
# ===============================

class ItemBase(BaseModel):
    """Base item model for shared fields"""
    name: str = Field(..., min_length=1, max_length=100, description="Name of the item")
    description: Optional[str] = Field(None, max_length=500, description="Description of the item")
    price: float = Field(..., gt=0, description="Price must be greater than 0")


class ItemCreate(ItemBase):
    """Model for creating new items"""
    pass


class ItemUpdate(BaseModel):
    """Model for updating items (all fields optional)"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)


class ItemPartialUpdate(BaseModel):
    """Model for partial updates (PATCH)"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)


class ItemResponse(ItemBase):
    """Model for item responses"""
    id: int
    created_at: str
    updated_at: Optional[str] = None


class MessageResponse(BaseModel):
    """Standard response model for messages"""
    message: str
    status: str = "success"
    data: Optional[Any] = None


# ===============================
# ROOT ENDPOINT
# ===============================

@app.get("/", response_model=MessageResponse, tags=["Root"])
async def root():
    """
    Root endpoint - Welcome message
    
    This is typically used as a health check or welcome endpoint.
    """
    return MessageResponse(message="Welcome to FastAPI Educational Template!")


# ===============================
# GET METHODS
# ===============================

@app.get("/health", response_model=MessageResponse, tags=["Health"])
async def health_check():
    """
    Health check endpoint
    
    Returns the current status of the API.
    Commonly used by load balancers and monitoring systems.
    """
    return MessageResponse(
        message="API is healthy",
        status="healthy"
    )

@app.get("/user", response_model=MessageResponse, tags=["User"])
async def get_user():
    """
    GET - Retrieve the user information

    This endpoint returns the user information.
    """
    user = {
        "id": 1,
        "username": "example_user",
        "email": "user@example.com"
    }
    return MessageResponse(message="User information", data=user, status="success")

@app.get("/isPalindrome", response_model=MessageResponse, tags=["Palindrome"])
async def is_palindrome(text: str):
    """
    GET - Check if a string is a palindrome

    This endpoint checks if the provided string is a palindrome.
    """
    is_palindrome = text == text[::-1]
    return MessageResponse(message="Palindrome check", data={"is_palindrome": is_palindrome})

@app.get("/items", response_model=List[ItemResponse], tags=["Items"])
async def get_all_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of items to return"),
    search: Optional[str] = Query(None, description="Search in item names")
):
    """
    GET - Retrieve all items with optional filtering
    
    Features:
    - Pagination with skip/limit
    - Search functionality
    - Query parameter validation
    """
    items = list(items_db.values())
    
    # Apply search filter if provided
    if search:
        items = [item for item in items if search.lower() in item["name"].lower()]
    
    # Apply pagination
    items = items[skip:skip + limit]
    
    return items


@app.get("/items/{item_id}", response_model=ItemResponse, tags=["Items"])
async def get_item(
    item_id: int = Path(..., gt=0, description="The ID of the item to retrieve")
):
    """
    GET - Retrieve a specific item by ID
    
    Features:
    - Path parameter validation
    - 404 error handling
    - Detailed error messages
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    
    return items_db[item_id]


# ===============================
# POST METHODS
# ===============================

@app.post("/items", response_model=ItemResponse, status_code=status.HTTP_201_CREATED, tags=["Items"])
async def create_item(item: ItemCreate):
    """
    POST - Create a new item
    
    Features:
    - Request body validation
    - Automatic ID generation
    - 201 Created status code
    - Timestamp generation
    """
    global next_id
    
    new_item = {
        "id": next_id,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "created_at": datetime.now().isoformat(),
        "updated_at": None
    }
    
    items_db[next_id] = new_item
    next_id += 1
    
    return new_item


@app.post("/items/bulk", response_model=List[ItemResponse], status_code=status.HTTP_201_CREATED, tags=["Items"])
async def create_multiple_items(items: List[ItemCreate]):
    """
    POST - Create multiple items at once
    
    Features:
    - Bulk operations
    - List validation
    - Atomic-like behavior (all or nothing)
    """
    global next_id
    
    if not items:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one item must be provided"
        )
    
    created_items = []
    for item in items:
        new_item = {
            "id": next_id,
            "name": item.name,
            "description": item.description,
            "price": item.price,
            "created_at": datetime.now().isoformat(),
            "updated_at": None
        }
        items_db[next_id] = new_item
        created_items.append(new_item)
        next_id += 1
    
    return created_items


# ===============================
# PUT METHODS
# ===============================

@app.put("/items/{item_id}", response_model=ItemResponse, tags=["Items"])
async def update_item(
    item_id: int = Path(..., gt=0, description="The ID of the item to update"),
    item: ItemUpdate = Body(..., description="Updated item data")
):
    """
    PUT - Complete update of an item
    
    Features:
    - Replace entire resource
    - Partial field updates
    - Timestamp tracking
    - 404 handling
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    
    # Update only provided fields
    existing_item = items_db[item_id].copy()
    update_data = item.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        existing_item[field] = value
    
    existing_item["updated_at"] = datetime.now().isoformat()
    items_db[item_id] = existing_item
    
    return existing_item


# ===============================
# PATCH METHODS
# ===============================

@app.patch("/items/{item_id}", response_model=ItemResponse, tags=["Items"])
async def partial_update_item(
    item_id: int = Path(..., gt=0, description="The ID of the item to partially update"),
    item: ItemPartialUpdate = Body(..., description="Partial item data")
):
    """
    PATCH - Partial update of an item
    
    Features:
    - Update only specified fields
    - Maintains existing data
    - Validation on updated fields only
    - Semantic difference from PUT
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    
    # Get current item
    existing_item = items_db[item_id].copy()
    
    # Update only fields that were provided
    update_data = item.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided for update"
        )
    
    for field, value in update_data.items():
        existing_item[field] = value
    
    existing_item["updated_at"] = datetime.now().isoformat()
    items_db[item_id] = existing_item
    
    return existing_item


# ===============================
# DELETE METHODS
# ===============================

@app.delete("/items/{item_id}", response_model=MessageResponse, tags=["Items"])
async def delete_item(
    item_id: int = Path(..., gt=0, description="The ID of the item to delete")
):
    """
    DELETE - Remove a specific item
    
    Features:
    - Resource removal
    - 404 handling
    - Confirmation message
    - Idempotent behavior
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    
    deleted_item = items_db.pop(item_id)
    
    return MessageResponse(
        message=f"Item '{deleted_item['name']}' with id {item_id} has been deleted",
        status="deleted"
    )


@app.delete("/items", response_model=MessageResponse, tags=["Items"])
async def delete_all_items():
    """
    DELETE - Remove all items
    
    Features:
    - Bulk deletion
    - Confirmation message
    - Dangerous operation (use with caution)
    """
    count = len(items_db)
    items_db.clear()
    global next_id
    next_id = 1  # Reset ID counter
    
    return MessageResponse(
        message=f"All {count} items have been deleted",
        status="deleted"
    )


# ===============================
# HEAD METHOD
# ===============================

@app.head("/items/{item_id}", tags=["Items"])
async def head_item(
    item_id: int = Path(..., gt=0, description="The ID of the item to check")
):
    """
    HEAD - Check if an item exists without returning the body
    
    Features:
    - Same as GET but returns only headers
    - Useful for checking existence
    - Bandwidth efficient
    - Cache validation
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Item with id {item_id} not found"
        )
    
    # HEAD returns same headers as GET but no body
    return None


# ===============================
# OPTIONS METHOD
# ===============================

@app.options("/items", tags=["Items"])
async def options_items():
    """
    OPTIONS - Return allowed HTTP methods for the items endpoint
    
    Features:
    - CORS preflight support
    - Method discovery
    - API introspection
    """
    return {
        "allowed_methods": ["GET", "POST", "DELETE", "HEAD", "OPTIONS"],
        "description": "Items collection endpoint",
        "supported_features": [
            "pagination",
            "search",
            "bulk_operations"
        ]
    }


@app.options("/items/{item_id}", tags=["Items"])
async def options_item(item_id: int = Path(..., gt=0)):
    """
    OPTIONS - Return allowed HTTP methods for a specific item
    """
    return {
        "allowed_methods": ["GET", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"],
        "description": "Individual item endpoint",
        "supported_features": [
            "full_update",
            "partial_update",
            "existence_check"
        ]
    }


# ===============================
# ADDITIONAL EDUCATIONAL ENDPOINTS
# ===============================

@app.get("/demo/status-codes", tags=["Demo"])
async def demo_status_codes(
    code: int = Query(200, description="HTTP status code to return")
):
    """
    Demo endpoint showing different HTTP status codes
    
    Common codes:
    - 200: OK
    - 201: Created
    - 400: Bad Request
    - 401: Unauthorized
    - 403: Forbidden
    - 404: Not Found
    - 500: Internal Server Error
    """
    status_messages = {
        200: "OK - Request successful",
        201: "Created - Resource created successfully",
        204: "No Content - Request successful, no content to return",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        403: "Forbidden - Access denied",
        404: "Not Found - Resource not found",
        409: "Conflict - Resource conflict",
        422: "Unprocessable Entity - Validation error",
        500: "Internal Server Error - Server error"
    }
    
    message = status_messages.get(code, f"HTTP {code}")
    
    raise HTTPException(status_code=code, detail=message)


@app.get("/demo/query-params", tags=["Demo"])
async def demo_query_parameters(
    required_param: str = Query(..., description="This parameter is required"),
    optional_param: str = Query("default_value", description="This parameter is optional"),
    number_param: int = Query(42, ge=0, le=100, description="Number between 0 and 100"),
    list_param: List[str] = Query([], description="List of strings")
):
    """
    Demo endpoint showing different types of query parameters
    
    Example:
    /demo/query-params?required_param=test&optional_param=hello&number_param=25&list_param=a&list_param=b
    """
    return {
        "required_param": required_param,
        "optional_param": optional_param,
        "number_param": number_param,
        "list_param": list_param
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)