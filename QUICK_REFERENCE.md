# 🚀 QUICK REFERENCE GUIDE

## AI-Powered Retail Insights Assistant - Command Cheat Sheet

---

## 🔧 SETUP (One-Time)

```bash
# Activate virtual environment
cd c:\Users\satya\Downloads\Blend360
.\venv\Scripts\Activate.ps1

# Install dependencies (if needed)
pip install -r requirements.txt
```

---

## 📋 COMMON COMMANDS

### Run Interactive CLI
```bash
python retail_insights_assistant.py
```
Perfect for: Q&A sessions, quick queries

### Start API Server
```bash
python api_server.py
```
Perfect for: Integration with other apps, web applications

### Run Jupyter Notebook
```bash
jupyter notebook Retail_Analysis_Notebook.ipynb
```
Perfect for: Detailed analysis, visualizations, exploration

### Run Tests
```bash
python test_assistant.py
```
Perfect for: Validating system integrity

### Run Examples
```bash
python example_usage.py
```
Perfect for: Learning how to use the system

---

## 🤖 CLI EXAMPLE QUESTIONS

```
"What is our total revenue?"
"Show me the top 10 products"
"Sales by category"
"Which states have the highest sales?"
"What's the current inventory status?"
"Show me monthly sales trends"
"How many orders were fulfilled vs cancelled?"
"Which product category has best performance?"
"Geographic breakdown of sales"
"Data summary"
```

---

## 🌐 API QUICK REFERENCE

### Health Check
```bash
curl http://localhost:5000/api/health
```

### Query (Natural Language)
```bash
curl -X POST http://localhost:5000/api/query \
  -H "Content-Type: application/json" \
  -d '{"question": "Total revenue?"}'
```

### Sales Metrics
```bash
curl http://localhost:5000/api/metrics/sales
```

### Top Products
```bash
curl "http://localhost:5000/api/metrics/top-products?limit=5"
```

### Geographic Sales
```bash
curl http://localhost:5000/api/metrics/geography
```

### Export Report
```bash
curl http://localhost:5000/api/export/report > report.json
```

### Data Summary
```bash
curl http://localhost:5000/api/data-summary
```

### Category Performance
```bash
curl http://localhost:5000/api/metrics/category
```

### Inventory
```bash
curl http://localhost:5000/api/metrics/inventory
```

### Sales Trends
```bash
curl http://localhost:5000/api/metrics/trends
```

### Order Status
```bash
curl http://localhost:5000/api/metrics/order-status
```

---

## 🐍 PYTHON CODE SNIPPETS

### Basic Usage
```python
from retail_insights_assistant import RetailInsightsAssistant

# Initialize
assistant = RetailInsightsAssistant()

# Ask questions
result = assistant.process_query("Total revenue?")
print(result)
```

### Direct Analysis
```python
from retail_insights_assistant import RetailDataAnalyzer

analyzer = RetailDataAnalyzer()

# Get metrics
sales = analyzer.get_sales_metrics()
products = analyzer.get_top_products(limit=10)
categories = analyzer.get_sales_by_category()
states = analyzer.get_sales_by_state()
```

### Answer Questions
```python
result = analyzer.answer_question("Which products sell the most?")
print(result)
```

---

## 📊 DATA FILES AVAILABLE

```
Sales Dataset/
├── Amazon Sale Report.csv        (Main sales data)
├── Sale Report.csv               (Inventory)
├── International sale Report.csv (International sales)
├── Cloud Warehouse Compersion Chart.csv
├── Expense IIGF.csv
├── May-2022.csv
└── P  L March 2021.csv
```

---

## 🎯 KEY METRICS SHOWN

✅ Total Revenue  
✅ Total Orders  
✅ Average Order Value  
✅ Sales by Category  
✅ Top Products  
✅ Geographic Distribution  
✅ Inventory Status  
✅ Order Fulfillment Rate  
✅ Monthly Trends  
✅ Category Performance  

---

## 🐛 TROUBLESHOOTING

### Issue: venv not activating
```bash
# Try explicit path
C:\Users\satya\Downloads\Blend360\venv\Scripts\Activate.ps1
```

### Issue: Module not found
```bash
# Ensure venv is active, then reinstall
pip install -r requirements.txt
```

### Issue: API port in use
```bash
# Use different port
set PORT=5001
python api_server.py
```

### Issue: Data not loading
```bash
# Verify data folder exists
dir "Sales Dataset"
```

---

## 📁 FILE PURPOSES

| File | Purpose |
|------|---------|
| `retail_insights_assistant.py` | Main CLI application |
| `api_server.py` | REST API server |
| `Retail_Analysis_Notebook.ipynb` | Jupyter notebook |
| `config.py` | Configuration settings |
| `test_assistant.py` | Test suite |
| `example_usage.py` | Usage examples |
| `requirements.txt` | Python dependencies |
| `README.md` | Project guide |
| `API_DOCUMENTATION.md` | API reference |

---

## 🔌 API ENDPOINTS SUMMARY

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/health` | Health check |
| POST | `/api/query` | Ask questions |
| GET | `/api/data-summary` | Dataset info |
| GET | `/api/metrics/sales` | Sales metrics |
| GET | `/api/metrics/category` | Category sales |
| GET | `/api/metrics/top-products` | Top products |
| GET | `/api/metrics/geography` | Geographic sales |
| GET | `/api/metrics/inventory` | Inventory |
| GET | `/api/metrics/trends` | Sales trends |
| GET | `/api/metrics/order-status` | Order status |
| POST | `/api/chat` | Chat interface |
| GET | `/api/export/report` | Full report |

---

## ⚡ PERFORMANCE TIPS

✅ Use API for programmatic access  
✅ Cache frequently used queries  
✅ Limit top-n results for large datasets  
✅ Use specific queries instead of open-ended  
✅ Run bulk analysis in Jupyter notebook  

---

## 📖 DOCUMENTATION FILES

- **README.md** - Start here for project overview
- **API_DOCUMENTATION.md** - Complete API reference
- **example_usage.py** - Code examples
- **test_assistant.py** - Testing reference
- **PROJECT_COMPLETION_SUMMARY.md** - Full project details

---

## 🎓 LEARNING PATH

1. Read `README.md` for overview
2. Run `example_usage.py` to see in action
3. Try `retail_insights_assistant.py` for CLI
4. Start `api_server.py` and make API calls
5. Explore `Retail_Analysis_Notebook.ipynb` for deep dive
6. Run `test_assistant.py` to understand testing

---

## 🚀 DEPLOYMENT

**Development:**
```bash
python retail_insights_assistant.py
```

**Production API:**
```bash
python api_server.py
```

**Analysis:**
```bash
jupyter notebook Retail_Analysis_Notebook.ipynb
```

---

## 💬 EXAMPLE CONVERSATION

```
Assistant: Welcome to Retail Insights Assistant!

You: What is our total revenue?
Assistant: 
  • Total Revenue: 15,000,000.50
  • Total Orders: 5,000
  • Average Order Value: 3,000.00

You: Top 5 products?
Assistant:
  • JNE3781: 250 units
  • SET389: 195 units
  • J0341: 180 units
  • JNE3671: 165 units
  • AN201: 150 units

You: Geographic breakdown?
Assistant:
  • Maharashtra: 4,500,000.00
  • Karnataka: 2,800,000.00
  • Tamil Nadu: 2,200,000.00
```

---

## 📞 WHEN TO USE WHAT

**Use CLI when:**
- Quick ad-hoc queries
- Interactive exploration
- Command-line preference

**Use API when:**
- Integration with other systems
- Web applications
- Programmatic access
- Batch processing

**Use Notebook when:**
- Deep analysis needed
- Visualizations required
- Report generation
- Data exploration

---

**Version**: 1.0.0  
**Last Updated**: February 18, 2026  
**Status**: ✅ Ready for Use
