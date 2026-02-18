"""
Test Suite for Retail Insights Assistant
=====================================

This file contains test cases for the Retail Insights Assistant.
Run with: python test_assistant.py
"""

import unittest
import pandas as pd
from pathlib import Path
from retail_insights_assistant import RetailDataAnalyzer, RetailInsightsAssistant


class TestRetailDataAnalyzer(unittest.TestCase):
    """Test cases for RetailDataAnalyzer class."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.analyzer = RetailDataAnalyzer(data_dir="Sales Dataset")
    
    def test_data_loading(self):
        """Test if data is loaded correctly."""
        self.assertGreater(len(self.analyzer.data_cache), 0)
        print("✓ Data loading test passed")
    
    def test_amazon_sales_report_loaded(self):
        """Test if Amazon Sales Report is loaded."""
        self.assertIn('Amazon Sale Report', self.analyzer.data_cache)
        print("✓ Amazon Sales Report loaded")
    
    def test_get_sales_metrics(self):
        """Test getting sales metrics."""
        metrics = self.analyzer.get_sales_metrics()
        self.assertIn('total_orders', metrics)
        self.assertIn('total_revenue', metrics)
        self.assertIn('average_order_value', metrics)
        self.assertGreater(metrics['total_orders'], 0)
        print(f"✓ Sales metrics test passed: {metrics['total_orders']} orders")
    
    def test_get_sales_by_category(self):
        """Test category sales analysis."""
        categories = self.analyzer.get_sales_by_category()
        self.assertIsInstance(categories, dict)
        self.assertGreater(len(categories), 0)
        print(f"✓ Category analysis test passed: {len(categories)} categories")
    
    def test_get_top_products(self):
        """Test top products retrieval."""
        products = self.analyzer.get_top_products(limit=5)
        self.assertIsInstance(products, dict)
        self.assertLessEqual(len(products), 5)
        print(f"✓ Top products test passed: {len(products)} products")
    
    def test_get_sales_by_state(self):
        """Test geographic sales analysis."""
        states = self.analyzer.get_sales_by_state()
        self.assertIsInstance(states, dict)
        self.assertGreater(len(states), 0)
        print(f"✓ Geographic analysis test passed: {len(states)} states")
    
    def test_get_inventory_status(self):
        """Test inventory status retrieval."""
        inventory = self.analyzer.get_inventory_status()
        self.assertIsInstance(inventory, (dict, type({"error": ""})))
        print("✓ Inventory status test passed")
    
    def test_get_monthly_trends(self):
        """Test monthly trends analysis."""
        trends = self.analyzer.get_monthly_trends()
        self.assertIsInstance(trends, dict)
        print(f"✓ Monthly trends test passed: {len(trends)} periods")
    
    def test_get_fulfilled_vs_cancelled(self):
        """Test fulfilled vs cancelled orders."""
        status = self.analyzer.get_fulfilled_vs_cancelled()
        self.assertIsInstance(status, dict)
        self.assertGreater(len(status), 0)
        print(f"✓ Order status test passed: {len(status)} statuses")
    
    def test_get_dataset_summary(self):
        """Test dataset summary."""
        summary = self.analyzer.get_dataset_summary()
        self.assertIsInstance(summary, dict)
        self.assertGreater(len(summary), 0)
        print(f"✓ Dataset summary test passed: {len(summary)} datasets")


class TestRetailInsightsAssistant(unittest.TestCase):
    """Test cases for RetailInsightsAssistant class."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.assistant = RetailInsightsAssistant(data_dir="Sales Dataset")
    
    def test_assistant_initialization(self):
        """Test assistant initialization."""
        self.assertIsNotNone(self.assistant.analyzer)
        self.assertIsInstance(self.assistant.conversation_history, list)
        print("✓ Assistant initialization test passed")
    
    def test_process_revenue_query(self):
        """Test revenue query processing."""
        result = self.assistant.process_query("What is our total revenue?")
        self.assertIsInstance(result, str)
        print("✓ Revenue query test passed")
    
    def test_process_product_query(self):
        """Test product query processing."""
        result = self.assistant.process_query("What are the top products?")
        self.assertIsInstance(result, str)
        print("✓ Product query test passed")
    
    def test_process_category_query(self):
        """Test category query processing."""
        result = self.assistant.process_query("Sales by category?")
        self.assertIsInstance(result, str)
        print("✓ Category query test passed")
    
    def test_process_geography_query(self):
        """Test geography query processing."""
        result = self.assistant.process_query("Which states have highest sales?")
        self.assertIsInstance(result, str)
        print("✓ Geography query test passed")
    
    def test_conversation_history_tracking(self):
        """Test conversation history is tracked."""
        initial_count = len(self.assistant.conversation_history)
        self.assistant.process_query("Test query")
        self.assertEqual(len(self.assistant.conversation_history), initial_count + 1)
        print("✓ Conversation history tracking test passed")
    
    def test_invalid_question_handling(self):
        """Test handling of invalid questions."""
        result = self.assistant.process_query("")
        self.assertIsInstance(result, str)
        print("✓ Invalid question handling test passed")
    
    def test_format_response_string(self):
        """Test response formatting for string responses."""
        result = {
            "status": "success",
            "answer": "Test response string"
        }
        formatted = self.assistant._format_response(result)
        self.assertIsInstance(formatted, str)
        print("✓ String response formatting test passed")
    
    def test_format_response_dict(self):
        """Test response formatting for dict responses."""
        result = {
            "status": "success",
            "answer": {"key1": 100, "key2": 200.50}
        }
        formatted = self.assistant._format_response(result)
        self.assertIsInstance(formatted, str)
        self.assertIn("key1", formatted)
        print("✓ Dict response formatting test passed")


class TestNaturalLanguageParsing(unittest.TestCase):
    """Test natural language pattern matching."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.analyzer = RetailDataAnalyzer(data_dir="Sales Dataset")
    
    def test_revenue_query_patterns(self):
        """Test various revenue query patterns."""
        questions = [
            "What is our total revenue?",
            "Total sales amount?",
            "How much revenue did we make?",
            "Revenue numbers?",
        ]
        
        for question in questions:
            result = self.analyzer.answer_question(question)
            self.assertEqual(result["status"], "success")
        
        print(f"✓ Revenue pattern test passed: {len(questions)} patterns")
    
    def test_product_query_patterns(self):
        """Test various product query patterns."""
        questions = [
            "What are the top products?",
            "Which products sell the most?",
            "Top selling items?",
            "Best products?",
        ]
        
        for question in questions:
            result = self.analyzer.answer_question(question)
            self.assertEqual(result["status"], "success")
        
        print(f"✓ Product pattern test passed: {len(questions)} patterns")
    
    def test_category_query_patterns(self):
        """Test various category query patterns."""
        questions = [
            "Sales by category",
            "Category performance?",
            "Which category is best?",
            "Category breakdown",
        ]
        
        for question in questions:
            result = self.analyzer.answer_question(question)
            self.assertEqual(result["status"], "success")
        
        print(f"✓ Category pattern test passed: {len(questions)} patterns")


class TestDataIntegrity(unittest.TestCase):
    """Test data integrity and consistency."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.analyzer = RetailDataAnalyzer(data_dir="Sales Dataset")
    
    def test_no_negative_revenue(self):
        """Test that revenue values are non-negative where appropriate."""
        metrics = self.analyzer.get_sales_metrics()
        self.assertGreaterEqual(metrics.get('total_revenue', 0), 0)
        print("✓ Revenue integrity test passed")
    
    def test_no_negative_quantities(self):
        """Test that quantities are non-negative."""
        metrics = self.analyzer.get_sales_metrics()
        self.assertGreaterEqual(metrics.get('total_quantity', 0), 0)
        print("✓ Quantity integrity test passed")
    
    def test_average_order_value_reasonable(self):
        """Test that average order value is reasonable."""
        metrics = self.analyzer.get_sales_metrics()
        aov = metrics.get('average_order_value', 0)
        self.assertGreater(aov, 0)
        self.assertLess(aov, 1000000)  # Reasonable upper bound
        print("✓ Average order value integrity test passed")


class TestErrorHandling(unittest.TestCase):
    """Test error handling and edge cases."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures."""
        cls.analyzer = RetailDataAnalyzer(data_dir="Sales Dataset")
        cls.assistant = RetailInsightsAssistant(data_dir="Sales Dataset")
    
    def test_invalid_data_directory(self):
        """Test handling of invalid data directory."""
        analyzer = RetailDataAnalyzer(data_dir="nonexistent_directory")
        summary = analyzer.get_dataset_summary()
        self.assertEqual(len(summary), 0)
        print("✓ Invalid directory handling test passed")
    
    def test_unknown_query_pattern(self):
        """Test handling of unknown query patterns."""
        result = self.analyzer.answer_question("Tell me a joke about retail")
        self.assertIn("status", result)
        print("✓ Unknown query pattern handling test passed")
    
    def test_empty_query_string(self):
        """Test handling of empty query string."""
        result = self.analyzer.answer_question("")
        self.assertIn("status", result)
        print("✓ Empty query handling test passed")


def run_all_tests():
    """Run all tests."""
    print("\n" + "=" * 80)
    print("🧪 RETAIL INSIGHTS ASSISTANT - TEST SUITE")
    print("=" * 80 + "\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestRetailDataAnalyzer))
    suite.addTests(loader.loadTestsFromTestCase(TestRetailInsightsAssistant))
    suite.addTests(loader.loadTestsFromTestCase(TestNaturalLanguageParsing))
    suite.addTests(loader.loadTestsFromTestCase(TestDataIntegrity))
    suite.addTests(loader.loadTestsFromTestCase(TestErrorHandling))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 80)
    print("📊 TEST SUMMARY")
    print("=" * 80)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 80 + "\n")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
