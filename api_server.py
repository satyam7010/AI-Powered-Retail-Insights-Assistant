from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import sys
from datetime import datetime
import traceback

# Import the retail insights assistant
from retail_insights_assistant import RetailInsightsAssistant, RetailDataAnalyzer

app = Flask(__name__)
CORS(app)

# Initialize the assistant
assistant = RetailInsightsAssistant()

# ==================== API ENDPOINTS ====================

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Retail Insights Assistant API"
    }), 200


@app.route('/api/query', methods=['POST'])
def query():
    """Process a natural language query."""
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({"error": "Missing 'question' field"}), 400
        
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({"error": "Question cannot be empty"}), 400
        
        result = assistant.analyzer.answer_question(question)
        
        return jsonify({
            "status": "success",
            "question": question,
            "data": result.get("answer", {}),
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/data-summary', methods=['GET'])
def data_summary():
    """Get summary of all loaded datasets."""
    try:
        summary = assistant.analyzer.get_dataset_summary()
        
        return jsonify({
            "status": "success",
            "data": summary,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/sales', methods=['GET'])
def sales_metrics():
    """Get key sales metrics."""
    try:
        metrics = assistant.analyzer.get_sales_metrics()
        
        return jsonify({
            "status": "success",
            "data": metrics,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/category', methods=['GET'])
def category_metrics():
    """Get sales by category."""
    try:
        data = assistant.analyzer.get_sales_by_category()
        
        return jsonify({
            "status": "success",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/top-products', methods=['GET'])
def top_products():
    """Get top selling products."""
    try:
        limit = request.args.get('limit', 10, type=int)
        data = assistant.analyzer.get_top_products(limit=limit)
        
        return jsonify({
            "status": "success",
            "data": data,
            "limit": limit,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/geography', methods=['GET'])
def geography_metrics():
    """Get sales by geographic region (state)."""
    try:
        data = assistant.analyzer.get_sales_by_state()
        
        return jsonify({
            "status": "success",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/inventory', methods=['GET'])
def inventory_metrics():
    """Get inventory status."""
    try:
        data = assistant.analyzer.get_inventory_status()
        
        return jsonify({
            "status": "success",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/trends', methods=['GET'])
def trend_metrics():
    """Get sales trends over time."""
    try:
        data = assistant.analyzer.get_monthly_trends()
        
        return jsonify({
            "status": "success",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/metrics/order-status', methods=['GET'])
def order_status_metrics():
    """Get order fulfillment status distribution."""
    try:
        data = assistant.analyzer.get_fulfilled_vs_cancelled()
        
        return jsonify({
            "status": "success",
            "data": data,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/chat', methods=['POST'])
def chat():
    """Multi-turn conversation endpoint."""
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({"error": "Missing 'message' field"}), 400
        
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({"error": "Message cannot be empty"}), 400
        
        result = assistant.analyzer.answer_question(message)
        response = assistant._format_response(result)
        
        return jsonify({
            "status": "success",
            "message": message,
            "response": response,
            "data": result.get("answer", {}),
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "traceback": traceback.format_exc(),
            "timestamp": datetime.now().isoformat()
        }), 500


@app.route('/api/export/report', methods=['GET'])
def export_report():
    """Generate a comprehensive business report."""
    try:
        report = {
            "title": "Retail Business Intelligence Report",
            "generated_at": datetime.now().isoformat(),
            "sections": {
                "sales_metrics": assistant.analyzer.get_sales_metrics(),
                "category_performance": assistant.analyzer.get_sales_by_category(),
                "top_products": assistant.analyzer.get_top_products(limit=15),
                "geographic_distribution": assistant.analyzer.get_sales_by_state(),
                "inventory_status": assistant.analyzer.get_inventory_status(),
                "sales_trends": assistant.analyzer.get_monthly_trends(),
                "order_status": assistant.analyzer.get_fulfilled_vs_cancelled()
            }
        }
        
        return jsonify({
            "status": "success",
            "report": report,
            "timestamp": datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        "status": "error",
        "error": "Endpoint not found",
        "message": "Please check the API documentation for available endpoints.",
        "timestamp": datetime.now().isoformat()
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({
        "status": "error",
        "error": "Internal server error",
        "timestamp": datetime.now().isoformat()
    }), 500


if __name__ == '__main__':
    # Run the Flask app
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'False') == 'True'
    
    print("\n" + "=" * 60)
    print("🚀 RETAIL INSIGHTS API SERVER")
    print("=" * 60)
    print(f"\n✓ API running on http://localhost:{port}")
    print("\nAvailable endpoints:")
    print("  POST /api/query - Ask natural language questions")
    print("  GET  /api/data-summary - Get data summary")
    print("  GET  /api/metrics/sales - Sales metrics")
    print("  GET  /api/metrics/category - Category sales")
    print("  GET  /api/metrics/top-products - Top products")
    print("  GET  /api/metrics/geography - Geographic sales")
    print("  GET  /api/metrics/inventory - Inventory status")
    print("  GET  /api/metrics/trends - Sales trends")
    print("  GET  /api/metrics/order-status - Order status")
    print("  POST /api/chat - Chat interface")
    print("  GET  /api/export/report - Generate report")
    print("\nDocumentation available at /docs\n")
    print("=" * 60 + "\n")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
