import os
import pandas as pd
import numpy as np
from datetime import datetime
from pathlib import Path
import json
import re
from typing import Dict, List, Tuple
import warnings
warnings.filterwarnings('ignore')

class RetailDataAnalyzer:
    """Analyzes retail sales data and provides business insights."""
    
    def __init__(self, data_dir: str = "Sales Dataset"):
        """Initialize the analyzer with data directory."""
        self.data_dir = data_dir
        self.data_cache = {}
        self.analysis_results = {}
        self.load_all_data()
    
    def load_all_data(self):
        """Load all CSV files from the data directory."""
        data_path = Path(self.data_dir)
        
        if not data_path.exists():
            print(f"Warning: Data directory '{self.data_dir}' not found.")
            return
        
        csv_files = list(data_path.glob("*.csv"))
        
        for file in csv_files:
            try:
                df = pd.read_csv(file)
                file_name = file.stem
                self.data_cache[file_name] = df
                print(f"✓ Loaded: {file.name} ({len(df)} rows, {len(df.columns)} columns)")
            except Exception as e:
                print(f"✗ Error loading {file.name}: {str(e)}")
    
    def get_dataset_summary(self):
        """Get summary statistics for all loaded datasets."""
        summary = {}
        for name, df in self.data_cache.items():
            summary[name] = {
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": list(df.columns),
                "memory_usage_mb": df.memory_usage(deep=True).sum() / 1024**2
            }
        return summary
    
    def get_sales_metrics(self):
        """Extract key sales metrics from Amazon Sales Report."""
        if "Amazon Sale Report" not in self.data_cache:
            return {"error": "Amazon Sale Report not found"}
        
        df = self.data_cache["Amazon Sale Report"].copy()
        
        # Clean amount column
        df['Amount'] = pd.to_numeric(df.get('Amount', 0), errors='coerce').fillna(0)
        df['Qty'] = pd.to_numeric(df.get('Qty', 0), errors='coerce').fillna(0)
        
        metrics = {
            "total_orders": len(df),
            "total_revenue": float(df['Amount'].sum()),
            "total_quantity": int(df['Qty'].sum()),
            "average_order_value": float(df[df['Amount'] > 0]['Amount'].mean()) if len(df[df['Amount'] > 0]) > 0 else 0,
        }
        
        # Order status distribution
        if 'Status' in df.columns:
            metrics['order_status_distribution'] = df['Status'].value_counts().to_dict()
        
        return metrics
    
    def get_sales_by_category(self):
        """Get sales breakdown by category."""
        if "Amazon Sale Report" not in self.data_cache:
            return {"error": "Amazon Sale Report not found"}
        
        df = self.data_cache["Amazon Sale Report"].copy()
        df['Amount'] = pd.to_numeric(df.get('Amount', 0), errors='coerce').fillna(0)
        df['Qty'] = pd.to_numeric(df.get('Qty', 0), errors='coerce').fillna(0)
        
        if 'Category' not in df.columns:
            return {"error": "Category column not found"}
        
        category_sales = df.groupby('Category').agg({
            'Amount': 'sum',
            'Qty': 'sum',
            'Order ID': 'count'
        }).rename(columns={'Order ID': 'Orders'}).to_dict('index')
        
        return category_sales
    
    def get_top_products(self, limit: int = 10):
        """Get top selling products by quantity."""
        if "Amazon Sale Report" not in self.data_cache:
            return {"error": "Amazon Sale Report not found"}
        
        df = self.data_cache["Amazon Sale Report"].copy()
        df['Qty'] = pd.to_numeric(df.get('Qty', 0), errors='coerce').fillna(0)
        
        if 'Style' not in df.columns:
            return {"error": "Style column not found"}
        
        top_products = df.groupby('Style')['Qty'].sum().sort_values(ascending=False).head(limit).to_dict()
        return top_products
    
    def get_sales_by_state(self):
        """Get sales distribution by shipping state."""
        if "Amazon Sale Report" not in self.data_cache:
            return {"error": "Amazon Sale Report not found"}
        
        df = self.data_cache["Amazon Sale Report"].copy()
        df['Amount'] = pd.to_numeric(df.get('Amount', 0), errors='coerce').fillna(0)
        
        if 'ship-state' not in df.columns:
            return {"error": "ship-state column not found"}
        
        state_sales = df.groupby('ship-state')['Amount'].sum().sort_values(ascending=False).to_dict()
        return state_sales
    
    def get_inventory_status(self):
        """Get current inventory status from Sale Report."""
        if "Sale Report" not in self.data_cache:
            return {"error": "Sale Report not found"}
        
        df = self.data_cache["Sale Report"].copy()
        df['Stock'] = pd.to_numeric(df.get('Stock', 0), errors='coerce').fillna(0)
        
        if 'Category' not in df.columns:
            return {"error": "Category column not found"}
        
        inventory = df.groupby('Category').agg({
            'Stock': 'sum',
            'SKU Code': 'count'
        }).rename(columns={'SKU Code': 'SKU_Count'}).to_dict('index')
        
        return inventory
    
    def get_monthly_trends(self):
        """Get sales trends over time."""
        if "Amazon Sale Report" not in self.data_cache:
            return {"error": "Amazon Sale Report not found"}
        
        df = self.data_cache["Amazon Sale Report"].copy()
        df['Date'] = pd.to_datetime(df.get('Date', ''), format='%m-%d-%y', errors='coerce')
        df['Amount'] = pd.to_numeric(df.get('Amount', 0), errors='coerce').fillna(0)
        
        df_valid = df.dropna(subset=['Date'])
        if len(df_valid) == 0:
            return {"error": "No valid date data"}
        
        monthly_sales = df_valid.groupby(df_valid['Date'].dt.to_period('M'))['Amount'].sum().to_dict()
        return {str(k): v for k, v in monthly_sales.items()}
    
    def get_fulfilled_vs_cancelled(self):
        """Compare fulfilled vs cancelled orders."""
        if "Amazon Sale Report" not in self.data_cache:
            return {"error": "Amazon Sale Report not found"}
        
        df = self.data_cache["Amazon Sale Report"].copy()
        
        if 'Status' not in df.columns:
            return {"error": "Status column not found"}
        
        status_counts = df['Status'].value_counts().to_dict()
        return status_counts
    
    def answer_question(self, question: str) -> Dict:
        """Answer natural language business questions."""
        question_lower = question.lower()
        
        # Define question patterns and corresponding analysis methods
        patterns = {
            r'total.*revenue|revenue|total sales|how much.*sold': self.get_sales_metrics,
            r'top.*product|best selling|which product.*sell': self.get_top_products,
            r'category|sales.*category|category wise': self.get_sales_by_category,
            r'state|region|geographical|location': self.get_sales_by_state,
            r'inventory|stock|how many.*stock': self.get_inventory_status,
            r'trend|monthly|over time|time series': self.get_monthly_trends,
            r'fulfilled|cancelled|order status|delivery': self.get_fulfilled_vs_cancelled,
            r'summary|overview|data summary': self.get_dataset_summary,
        }
        
        # Find matching pattern
        for pattern, method in patterns.items():
            if re.search(pattern, question_lower):
                try:
                    result = method()
                    return {
                        "question": question,
                        "answer": result,
                        "timestamp": datetime.now().isoformat(),
                        "status": "success"
                    }
                except Exception as e:
                    return {
                        "question": question,
                        "error": str(e),
                        "status": "error"
                    }
        
        # Default response if no pattern matches
        return {
            "question": question,
            "answer": "I couldn't find a specific analysis for this question. Try asking about: total revenue, top products, category sales, states, inventory, trends, order status, or data summary.",
            "status": "no_pattern_match"
        }

class RetailInsightsAssistant:
    """Main assistant for answering retail business questions."""
    
    def __init__(self, data_dir: str = "Sales Dataset"):
        """Initialize the assistant."""
        self.analyzer = RetailDataAnalyzer(data_dir)
        self.conversation_history = []
    
    def process_query(self, query: str) -> str:
        """Process a natural language query."""
        result = self.analyzer.answer_question(query)
        self.conversation_history.append({
            "query": query,
            "result": result
        })
        return self._format_response(result)
    
    def _format_response(self, result: Dict) -> str:
        """Format the analysis result as a readable response."""
        if result.get("status") == "error":
            return f"Error: {result.get('error', 'Unknown error')}"
        
        if result.get("status") == "no_pattern_match":
            return result.get("answer", "I couldn't understand that question.")
        
        answer = result.get("answer", {})
        
        if isinstance(answer, str):
            return answer
        
        # Format dictionary responses
        if isinstance(answer, dict):
            formatted = "\n"
            for key, value in answer.items():
                if isinstance(value, (int, float)):
                    if isinstance(value, float):
                        formatted += f"  • {key}: {value:,.2f}\n"
                    else:
                        formatted += f"  • {key}: {value:,}\n"
                elif isinstance(value, dict):
                    formatted += f"  • {key}:\n"
                    for k, v in value.items():
                        if isinstance(v, (int, float)):
                            formatted += f"      - {k}: {v:,.2f}\n" if isinstance(v, float) else f"      - {k}: {v:,}\n"
                        else:
                            formatted += f"      - {k}: {v}\n"
                else:
                    formatted += f"  • {key}: {value}\n"
            return formatted
        
        return str(answer)
    
    def get_summary(self) -> str:
        """Get a complete summary of loaded data."""
        summary = self.analyzer.get_dataset_summary()
        response = "📊 **Retail Data Summary**\n"
        response += "=" * 50 + "\n\n"
        
        for dataset_name, info in summary.items():
            response += f"📄 {dataset_name}:\n"
            response += f"   Rows: {info['rows']:,}\n"
            response += f"   Columns: {info['columns']}\n"
            response += f"   Memory: {info['memory_usage_mb']:.2f} MB\n"
            response += f"   Columns: {', '.join(info['column_names'][:5])}\n\n"
        
        return response
    
    def interactive_session(self):
        """Start an interactive Q&A session."""
        print("\n" + "=" * 60)
        print("🛍️  AI-POWERED RETAIL INSIGHTS ASSISTANT")
        print("=" * 60)
        print("\nWelcome to the Retail Insights Assistant!")
        print("Ask questions about your sales data in natural language.\n")
        
        # Show initial summary
        print(self.get_summary())
        
        print("\nExample questions:")
        print("  • What is our total revenue?")
        print("  • Which are the top selling products?")
        print("  • Show sales by category")
        print("  • What's the inventory status?")
        print("  • Which states have the highest sales?")
        print("\nType 'quit' to exit or 'help' for more options.\n")
        
        while True:
            try:
                query = input("You: ").strip()
                
                if not query:
                    continue
                
                if query.lower() == 'quit':
                    print("\nThank you for using Retail Insights Assistant. Goodbye! 👋")
                    break
                
                if query.lower() == 'help':
                    print(self.get_summary())
                    continue
                
                response = self.process_query(query)
                print(f"\nAssistant: {response}\n")
                
            except KeyboardInterrupt:
                print("\n\nSession interrupted. Goodbye! 👋")
                break
            except Exception as e:
                print(f"\nError: {str(e)}\n")

if __name__ == "__main__":
    assistant = RetailInsightsAssistant()
    assistant.interactive_session()
