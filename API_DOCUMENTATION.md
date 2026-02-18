# Retail Insights Assistant - API Documentation

## Base URL
```
http://localhost:5000/api
```

## Overview
The Retail Insights Assistant API provides RESTful endpoints for accessing retail sales analytics and business intelligence. All responses are in JSON format.

---

## Endpoints

### 1. Health Check
**Check if the API server is running and healthy.**

```
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-02-18T10:30:00.123456",
  "service": "Retail Insights Assistant API"
}
```

**Status Code:** 200

---

### 2. Natural Language Query
**Ask questions about your sales data in natural language.**

```
POST /api/query
```

**Request Body:**
```json
{
  "question": "What is our total revenue?"
}
```

**Example Questions:**
- "What is our total revenue?"
- "Which are the top selling products?"
- "Show sales by category"
- "What's the inventory status?"
- "Which states have the highest sales?"

**Response:**
```json
{
  "status": "success",
  "question": "What is our total revenue?",
  "data": {
    "total_orders": 5000,
    "total_revenue": 15000000.50,
    "total_quantity": 12000,
    "average_order_value": 3000.00,
    "order_status_distribution": {
      "Shipped": 3500,
      "Delivered": 1200,
      "Cancelled": 300
    }
  },
  "timestamp": "2026-02-18T10:35:00.123456"
}
```

**Status Code:** 200 (Success), 400 (Missing question), 500 (Error)

---

### 3. Data Summary
**Get information about all loaded datasets.**

```
GET /api/data-summary
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "Amazon Sale Report": {
      "rows": 5000,
      "columns": 23,
      "column_names": [
        "index", "Order ID", "Date", "Status", "Fulfilment", "Sales Channel",
        "ship-service-level", "Style", "SKU", "Category", "Size", "ASIN",
        "Courier Status", "Qty", "currency", "Amount", "ship-city", "ship-state",
        "ship-postal-code", "ship-country", "promotion-ids", "B2B", "fulfilled-by"
      ],
      "memory_usage_mb": 4.85
    },
    "Sale Report": {
      "rows": 1000,
      "columns": 6,
      "column_names": ["index", "SKU Code", "Design No.", "Stock", "Category", "Size", "Color"],
      "memory_usage_mb": 0.15
    }
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 4. Sales Metrics
**Get key sales performance metrics.**

```
GET /api/metrics/sales
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "total_orders": 5000,
    "total_revenue": 15000000.50,
    "total_quantity": 12000,
    "average_order_value": 3000.00,
    "order_status_distribution": {
      "Shipped": 3500,
      "Delivered": 1200,
      "Cancelled": 300
    }
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 5. Sales by Category
**Get sales breakdown by product category.**

```
GET /api/metrics/category
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "Kurta": {
      "Amount": 5250000.00,
      "Qty": 3500,
      "Orders": 1400
    },
    "Leggings": {
      "Amount": 4200000.00,
      "Qty": 2800,
      "Orders": 1200
    },
    "Set": {
      "Amount": 3150000.00,
      "Qty": 2100,
      "Orders": 900
    }
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 6. Top Products
**Get best-selling products by quantity.**

```
GET /api/metrics/top-products?limit=10
```

**Query Parameters:**
- `limit` (optional): Number of products to return (default: 10, max: 100)

**Response:**
```json
{
  "status": "success",
  "data": {
    "JNE3781": 250,
    "SET389": 195,
    "J0341": 180,
    "JNE3671": 165,
    "AN201": 150
  },
  "limit": 10,
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 7. Geographic Sales
**Get sales distribution by shipping state/region.**

```
GET /api/metrics/geography
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "MAHARASHTRA": 4500000.00,
    "KARNATAKA": 2800000.00,
    "TAMIL NADU": 2200000.00,
    "TELANGANA": 2000000.00,
    "UTTAR PRADESH": 1800000.00,
    "DELHI": 1200000.00
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 8. Inventory Status
**Get current inventory levels by category.**

```
GET /api/metrics/inventory
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "AN : LEGGINGS": {
      "Stock": 2500,
      "SKU_Count": 85
    },
    "kurta": {
      "Stock": 3200,
      "SKU_Count": 120
    },
    "Set": {
      "Stock": 1800,
      "SKU_Count": 65
    }
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 9. Sales Trends
**Get sales trends over time (monthly breakdown).**

```
GET /api/metrics/trends
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "2022-04": 3500000.00,
    "2022-05": 3800000.00,
    "2022-06": 2200000.00
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 10. Order Status Distribution
**Get fulfillment status breakdown.**

```
GET /api/metrics/order-status
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "Shipped": 3500,
    "Delivered": 1200,
    "Cancelled": 300
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

### 11. Chat Interface
**Multi-turn conversation endpoint for extended queries.**

```
POST /api/chat
```

**Request Body:**
```json
{
  "message": "Tell me about our top performing categories"
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Tell me about our top performing categories",
  "response": "\n  • Kurta: 5250000.00\n  • Leggings: 4200000.00\n  • Set: 3150000.00\n",
  "data": {
    "Kurta": {
      "Amount": 5250000.00,
      "Qty": 3500,
      "Orders": 1400
    }
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 400 (Missing message), 500 (Error)

---

### 12. Export Full Report
**Generate and export a comprehensive business report.**

```
GET /api/export/report
```

**Response:**
```json
{
  "status": "success",
  "report": {
    "title": "Retail Business Intelligence Report",
    "generated_at": "2026-02-18T10:30:00.123456",
    "sections": {
      "sales_metrics": {
        "total_orders": 5000,
        "total_revenue": 15000000.50,
        "average_order_value": 3000.00
      },
      "category_performance": {
        "Kurta": {"Amount": 5250000.00, "Qty": 3500, "Orders": 1400}
      },
      "top_products": {
        "JNE3781": 250,
        "SET389": 195
      },
      "geographic_distribution": {
        "MAHARASHTRA": 4500000.00,
        "KARNATAKA": 2800000.00
      },
      "inventory_status": {
        "AN : LEGGINGS": {"Stock": 2500, "SKU_Count": 85}
      },
      "sales_trends": {
        "2022-04": 3500000.00,
        "2022-05": 3800000.00
      },
      "order_status": {
        "Shipped": 3500,
        "Delivered": 1200,
        "Cancelled": 300
      }
    }
  },
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

**Status Code:** 200 (Success), 500 (Error)

---

## Common Error Responses

### 400 - Bad Request
```json
{
  "error": "Missing 'question' field",
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

### 404 - Not Found
```json
{
  "status": "error",
  "error": "Endpoint not found",
  "message": "Please check the API documentation for available endpoints.",
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

### 500 - Internal Server Error
```json
{
  "status": "error",
  "error": "Error message here",
  "timestamp": "2026-02-18T10:30:00.123456"
}
```

---

## Request/Response Examples

### Example 1: cURL
```bash
# Query natural language
curl -X POST http://localhost:5000/api/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is total revenue?"}'

# Get sales metrics
curl http://localhost:5000/api/metrics/sales

# Get top products with limit
curl "http://localhost:5000/api/metrics/top-products?limit=5"
```

### Example 2: Python Requests
```python
import requests

# Query
response = requests.post(
    'http://localhost:5000/api/query',
    json={'question': 'Total revenue?'}
)
print(response.json())

# Metrics
response = requests.get('http://localhost:5000/api/metrics/sales')
print(response.json())
```

### Example 3: JavaScript Fetch
```javascript
// Query
fetch('http://localhost:5000/api/query', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({question: 'Total revenue?'})
})
.then(r => r.json())
.then(data => console.log(data));

// Metrics
fetch('http://localhost:5000/api/metrics/sales')
  .then(r => r.json())
  .then(data => console.log(data));
```

---

## Rate Limiting & Limits

- **Query Length**: Max 500 characters
- **Response Time**: Typically < 1 second
- **Concurrent Connections**: Unlimited
- **Rate Limit**: No rate limiting (configurable)

---

## Data Types

All numeric values are returned as:
- **Currency amounts**: Floating-point numbers (e.g., 15000000.50)
- **Quantities**: Integers (e.g., 5000)
- **Percentages**: Floating-point (0-100)
- **Timestamps**: ISO 8601 format (e.g., "2026-02-18T10:30:00")

---

## Best Practices

1. **Error Handling**: Always check the `status` field in responses
2. **Retry Logic**: Implement exponential backoff for 500 errors
3. **Caching**: Cache results when possible to improve performance
4. **Query Format**: Use natural language for better results
5. **Pagination**: Use `limit` parameter for large result sets

---

## Support

For API issues or questions:
- Check error messages in response body
- Review server logs for detailed error information
- Verify request format against documentation
- Ensure data files are in the correct location

---

**API Version**: 1.0.0  
**Last Updated**: February 18, 2026
