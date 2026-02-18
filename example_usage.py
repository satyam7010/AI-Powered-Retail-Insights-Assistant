"""
RETAIL INSIGHTS ASSISTANT - EXAMPLE USAGE GUIDE
===============================================

This file demonstrates various ways to use the Retail Insights Assistant.
"""

# ============================================================================
# EXAMPLE 1: Using the Assistant as a Python Module
# ============================================================================

from retail_insights_assistant import RetailInsightsAssistant

# Initialize the assistant
assistant = RetailInsightsAssistant(data_dir="Sales Dataset")

# Ask a question
query = "What is our total revenue?"
result = assistant.process_query(query)
print(f"Q: {query}")
print(f"A: {result}\n")

# Another query
query = "Show me top products"
result = assistant.process_query(query)
print(f"Q: {query}")
print(f"A: {result}\n")

# Geographic analysis
query = "Which states have the highest sales?"
result = assistant.process_query(query)
print(f"Q: {query}")
print(f"A: {result}\n")


# ============================================================================
# EXAMPLE 2: Using the RetailDataAnalyzer Directly
# ============================================================================

from retail_insights_assistant import RetailDataAnalyzer

# Create analyzer instance
analyzer = RetailDataAnalyzer(data_dir="Sales Dataset")

# Get specific metrics
print("Sales Metrics:")
print(analyzer.get_sales_metrics())
print("\n" + "="*80 + "\n")

print("Sales by Category:")
print(analyzer.get_sales_by_category())
print("\n" + "="*80 + "\n")

print("Top 10 Products:")
print(analyzer.get_top_products(limit=10))
print("\n" + "="*80 + "\n")

print("Inventory Status:")
print(analyzer.get_inventory_status())
print("\n" + "="*80 + "\n")


# ============================================================================
# EXAMPLE 3: Processing Multiple Queries in Batch
# ============================================================================

queries = [
    "What is the total revenue?",
    "How many orders were fulfilled?",
    "Which product category is best performing?",
    "What's the sales breakdown by state?",
    "What's the cancellation rate?",
]

print("\n" + "="*80)
print("BATCH QUERY PROCESSING")
print("="*80 + "\n")

for query in queries:
    result = assistant.process_query(query)
    print(f"Q: {query}")
    print(f"A: {result}")
    print("-" * 80)


# ============================================================================
# EXAMPLE 4: Conversation History
# ============================================================================

print("\n" + "="*80)
print("CONVERSATION HISTORY")
print("="*80 + "\n")

# Check conversation history
print(f"Total queries processed: {len(assistant.conversation_history)}")
print("\nQuery history:")
for i, item in enumerate(assistant.conversation_history, 1):
    print(f"{i}. {item['query']}")


# ============================================================================
# EXAMPLE 5: Using with Pandas Directly
# ============================================================================

import pandas as pd

# Load specific dataset
df_amazon = pd.read_csv("Sales Dataset/Amazon Sale Report.csv")

# Data exploration
print("\n" + "="*80)
print("DIRECT DATA EXPLORATION")
print("="*80 + "\n")

print(f"Total rows: {len(df_amazon):,}")
print(f"Total columns: {len(df_amazon.columns)}")
print(f"\nColumn names: {list(df_amazon.columns)}")

# Convert numeric columns
df_amazon['Amount'] = pd.to_numeric(df_amazon['Amount'], errors='coerce')
df_amazon['Qty'] = pd.to_numeric(df_amazon['Qty'], errors='coerce')

# Summary statistics
print("\n\nBasic Statistics:")
print(f"Total Revenue: ₹{df_amazon['Amount'].sum():,.2f}")
print(f"Total Orders: {len(df_amazon):,}")
print(f"Average Order Value: ₹{df_amazon['Amount'].mean():,.2f}")
print(f"Total Quantity Sold: {df_amazon['Qty'].sum():,.0f}")


# ============================================================================
# EXAMPLE 6: Advanced Analysis
# ============================================================================

print("\n" + "="*80)
print("ADVANCED ANALYSIS EXAMPLES")
print("="*80 + "\n")

# Category performance
print("Top 5 Categories by Revenue:")
top_categories = df_amazon.groupby('Category')['Amount'].sum().nlargest(5)
for idx, (cat, revenue) in enumerate(top_categories.items(), 1):
    print(f"  {idx}. {cat}: ₹{revenue:,.2f}")

# State performance
print("\n\nTop 5 States by Revenue:")
top_states = df_amazon.groupby('ship-state')['Amount'].sum().nlargest(5)
for idx, (state, revenue) in enumerate(top_states.items(), 1):
    print(f"  {idx}. {state}: ₹{revenue:,.2f}")

# Order status distribution
print("\n\nOrder Status Distribution:")
status_dist = df_amazon['Status'].value_counts()
for status, count in status_dist.items():
    pct = (count / len(df_amazon)) * 100
    print(f"  {status}: {count:,} ({pct:.1f}%)")


# ============================================================================
# EXAMPLE 7: Building Custom Reports
# ============================================================================

print("\n" + "="*80)
print("CUSTOM REPORT GENERATION")
print("="*80 + "\n")

def generate_executive_summary(analyzer):
    """Generate an executive summary report."""
    
    report = {
        "Report Title": "Executive Sales Summary",
        "Generated": pd.Timestamp.now().isoformat(),
        "General Metrics": analyzer.get_sales_metrics(),
        "Category Performance": analyzer.get_sales_by_category(),
        "Top Products": analyzer.get_top_products(limit=5),
        "Geographic Distribution": analyzer.get_sales_by_state(),
    }
    
    return report

# Generate report
report = generate_executive_summary(analyzer)

print("EXECUTIVE SALES SUMMARY")
print("-" * 80)
print(f"Report Generated: {report['Generated']}")
print("\nMetrics:")
for key, value in report['General Metrics'].items():
    if isinstance(value, (int, float)):
        print(f"  {key}: {value:,.2f}" if isinstance(value, float) else f"  {key}: {value:,}")


# ============================================================================
# EXAMPLE 8: Error Handling
# ============================================================================

print("\n" + "="*80)
print("ERROR HANDLING EXAMPLES")
print("="*80 + "\n")

# Query with no matching pattern
result = assistant.analyzer.answer_question("Tell me a joke")
print(f"Unmatched query result: {result}")

# This demonstrates that the system gracefully handles unknown queries


# ============================================================================
# EXAMPLE 9: Data Export
# ============================================================================

print("\n" + "="*80)
print("DATA EXPORT OPTIONS")
print("="*80 + "\n")

# Export to CSV
category_sales = analyzer.get_sales_by_category()
print("Category Sales export:")
print(category_sales)

# Export to JSON (example)
import json
export_data = {
    "timestamp": pd.Timestamp.now().isoformat(),
    "sales_metrics": analyzer.get_sales_metrics(),
}
print(f"\nJSON Export Ready: {json.dumps(export_data, indent=2)}")


# ============================================================================
# EXAMPLE 10: Natural Language Variations
# ============================================================================

print("\n" + "="*80)
print("NATURAL LANGUAGE QUERY VARIATIONS")
print("="*80 + "\n")

# Different ways to ask the same question
questions = [
    "What's our total revenue?",
    "How much revenue did we generate?",
    "Total sales amount?",
    "Revenue numbers?",
]

print("Testing different phrasings for the same query:\n")
for q in questions:
    result = assistant.analyzer.answer_question(q)
    print(f"Q: {q}")
    if result['status'] == 'success':
        print(f"✓ Matched pattern\n")
    else:
        print(f"Response: {result.get('answer', 'No data')}\n")


# ============================================================================
# INSTRUCTIONS FOR RUNNING THIS FILE
# ============================================================================

"""
To run this example file:

1. Activate virtual environment:
   .\venv\Scripts\Activate.ps1

2. Run the examples:
   python example_usage.py

3. Or run specific examples by modifying the main code at the bottom
"""

if __name__ == "__main__":
    print("\n" + "="*80)
    print("🎉 All examples completed successfully!")
    print("="*80 + "\n")
