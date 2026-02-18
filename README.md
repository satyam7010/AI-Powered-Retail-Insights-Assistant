# 🛍️ AI-Powered Retail Insights Assistant

## Project Overview

The **Retail Insights Assistant** is an intelligent analytics platform designed to analyze large retail sales datasets and answer business questions in natural language. Built with Python, it leverages data analysis and provides both interactive CLI and REST API interfaces.

### Features

✅ **Natural Language Queries** - Ask questions in plain English  
✅ **Multi-Dataset Analysis** - Analyze Amazon sales, inventory, financial data  
✅ **Real-time Insights** - Instant business metrics and KPIs  
✅ **REST API** - Easy integration with other applications  
✅ **Interactive CLI** - Q&A session with the assistant  
✅ **Comprehensive Visualizations** - Dashboards and charts  
✅ **Financial Analysis** - P&L statements and cost analysis  
✅ **Regional Analytics** - Geographic sales breakdown  

---

## 📋 Requirements

- Python 3.8+
- Virtual Environment (venv)
- See `requirements.txt` for all dependencies

---

## 🚀 Quick Start

### 1. Set Up Virtual Environment

```bash
# Navigate to project directory
cd c:\Users\satya\Downloads\Blend360

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1

# On Windows CMD:
venv\Scripts\activate.bat

# On macOS/Linux:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📊 Usage

### A. Interactive CLI Mode

Run the interactive Q&A session:

```bash
python retail_insights_assistant.py
```

**Example questions:**
- "What is our total revenue?"
- "Which are the top 5 selling products?"
- "Show me sales by category"
- "What's the inventory status?"
- "Which states have the highest sales?"
- "Compare fulfilled vs cancelled orders"

### B. REST API Server

Start the Flask API server:

```bash
python api_server.py
```

The API will run on `http://localhost:5000`

**API Endpoints:**

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/health` | Health check |
| POST | `/api/query` | Ask natural language questions |
| GET | `/api/data-summary` | Get data summary |
| GET | `/api/metrics/sales` | Key sales metrics |
| GET | `/api/metrics/category` | Sales by category |
| GET | `/api/metrics/top-products?limit=10` | Top products |
| GET | `/api/metrics/geography` | Sales by state |
| GET | `/api/metrics/inventory` | Inventory status |
| GET | `/api/metrics/trends` | Sales trends over time |
| GET | `/api/metrics/order-status` | Order fulfillment status |
| POST | `/api/chat` | Chat interface |
| GET | `/api/export/report` | Generate comprehensive report |

### C. Jupyter Notebook Analysis

Run the interactive Jupyter notebook for detailed analysis:

```bash
jupyter notebook Retail_Analysis_Notebook.ipynb
```

---

## 💻 API Usage Examples

### Example 1: Query Sales Data

```bash
curl -X POST http://localhost:5000/api/query \
  -H "Content-Type: application/json" \
  -d "{\"question\": \"What is our total revenue?\"}"
```

**Response:**
```json
{
  "status": "success",
  "question": "What is our total revenue?",
  "data": {
    "total_revenue": 15000000.50,
    "total_orders": 5000,
    "total_quantity": 12000,
    "average_order_value": 3000.00
  }
}
```

### Example 2: Get Top Products

```bash
curl http://localhost:5000/api/metrics/top-products?limit=5
```

### Example 3: Geographic Analysis

```bash
curl http://localhost:5000/api/metrics/geography
```

### Example 4: Export Report

```bash
curl http://localhost:5000/api/export/report > report.json
```

---

## 📁 Project Structure

```
Blend360/
├── requirements.txt                      # Python dependencies
├── venv/                                 # Virtual environment
├── retail_insights_assistant.py          # Main CLI application
├── api_server.py                         # REST API server
├── Retail_Analysis_Notebook.ipynb        # Jupyter notebook
├── Sales Dataset/                        # Data folder
│   ├── Amazon Sale Report.csv
│   ├── International sale Report.csv
│   ├── Sale Report.csv
│   ├── Cloud Warehouse Compersion Chart.csv
│   ├── Expense IIGF.csv
│   ├── May-2022.csv
│   └── P  L March 2021.csv
└── README.md                             # This file
```

---

## 🔍 Supported Queries

The system can understand and respond to questions like:

**Sales & Revenue:**
- "What is our total revenue?"
- "How many orders did we receive?"
- "What's the average order value?"

**Products:**
- "Which are the top selling products?"
- "Show me top 10 products by quantity"
- "What products are selling the most?"

**Categories:**
- "Sales by category"
- "Which category has the highest revenue?"
- "Compare category performance"

**Geography:**
- "Which states have the highest sales?"
- "Sales by region"
- "Geographic breakdown of orders"

**Inventory:**
- "What's the current inventory status?"
- "How many items in stock?"
- "Inventory by category"

**Trends:**
- "Show me sales trends over time"
- "What are the monthly trends?"
- "How have sales changed?"

**Order Status:**
- "How many orders were fulfilled?"
- "What's the cancellation rate?"
- "Fulfilled vs cancelled orders"

---

## 📊 Data Formats Supported

The system analyzes CSV files containing:

- **Order Data**: Order ID, Date, Status, Amount, Quantity
- **Product Data**: SKU, Category, Size, Color, Stock
- **Geographic Data**: State, Region, Country, Shipping Info
- **Financial Data**: Revenue, Expenses, Profit & Loss

---

## 🛠️ Advanced Features

### Natural Language Processing
- Pattern matching for various question formats
- Flexible query interpretation
- Contextual understanding

### Data Analysis Capabilities
- Aggregations and grouping
- Time-series analysis
- Statistical summaries
- Trend identification

### API Features
- Multi-format responses (JSON, CSV export)
- Parameterized queries
- Comprehensive error handling
- Rate limiting ready

---

## 🐛 Troubleshooting

**Issue**: Virtual environment not activating
```bash
# Try with full path
"C:\Users\satya\Downloads\Blend360\venv\Scripts\Activate.ps1"
```

**Issue**: Module not found error
```bash
# Ensure venv is activated and pip install is complete
pip list  # Check installed packages
```

**Issue**: API port already in use
```bash
# Use different port
PORT=5001 python api_server.py
```

---

## 📝 Example Workflow

1. **Start the API server:**
   ```bash
   python api_server.py
   ```

2. **In another terminal, query the data:**
   ```bash
   curl -X POST http://localhost:5000/api/query \
     -H "Content-Type: application/json" \
     -d "{\"question\": \"What are the top 5 products?\"}"
   ```

3. **Or run the interactive CLI:**
   ```bash
   python retail_insights_assistant.py
   ```

4. **Or use the Jupyter notebook:**
   ```bash
   jupyter notebook Retail_Analysis_Notebook.ipynb
   ```

---

## 🎯 Key Metrics Tracked

- **Total Revenue** - Sum of all sales
- **Order Count** - Number of transactions
- **Average Order Value** - Revenue per order
- **Fulfillment Rate** - Completed vs cancelled
- **Geographic Distribution** - Regional breakdown
- **Product Performance** - Top/bottom sellers
- **Time Trends** - Daily/weekly/monthly patterns
- **Category Performance** - Revenue by category

---

## 📈 Use Cases

1. **Executive Dashboard** - High-level business metrics
2. **Sales Analysis** - Identify trends and opportunities
3. **Inventory Management** - Stock level monitoring
4. **Regional Strategies** - Geographic performance
5. **Product Planning** - Bestseller analysis
6. **Financial Reporting** - P&L analysis
7. **Performance Tracking** - KPI monitoring

---

## 🔒 Best Practices

- Keep the virtual environment activated during sessions
- Regularly update dependencies
- Backup data before running analysis
- Use API for production integrations
- Monitor query performance for large datasets

---

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify data format matches expected CSV structure
3. Ensure all dependencies are installed
4. Check API logs for detailed error messages

---

## 📜 License

This project is created for Blend360 GEN-AI Interview Assignment.

---

**Last Updated**: February 18, 2026  
**Version**: 1.0.0
