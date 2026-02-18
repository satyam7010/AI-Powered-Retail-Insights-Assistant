# Retail Insights Assistant - Configuration
# This file contains configuration settings for the application

import os
from pathlib import Path

# ==================== ENVIRONMENT ====================
ENV = os.environ.get('ENV', 'development')
DEBUG = os.environ.get('DEBUG', 'True') == 'True'
LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')

# ==================== PATHS ====================
PROJECT_ROOT = Path(__file__).parent.absolute()
DATA_DIR = os.path.join(PROJECT_ROOT, 'Sales Dataset')
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'outputs')
LOGS_DIR = os.path.join(PROJECT_ROOT, 'logs')

# Create directories if they don't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

# ==================== API SERVER ====================
API_HOST = os.environ.get('API_HOST', '0.0.0.0')
API_PORT = int(os.environ.get('API_PORT', 5000))
API_WORKERS = int(os.environ.get('API_WORKERS', 4))
API_TIMEOUT = int(os.environ.get('API_TIMEOUT', 30))

# CORS Settings
CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '*').split(',')
CORS_METHODS = ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS']
CORS_HEADERS = ['Content-Type', 'Authorization']

# ==================== DATABASE ====================
DB_URL = os.environ.get('DB_URL', 'sqlite:///app.db')
DB_ECHO = DEBUG

# ==================== DATA PROCESSING ====================
# CSV loading settings
CSV_ENCODING = 'utf-8'
CSV_DELIMITER = ','
CHUNK_SIZE = 10000  # For processing large files

# Data cleaning settings
REMOVE_DUPLICATES = True
FILL_MISSING_VALUES = False
CONVERT_TYPES = True

# ==================== ANALYSIS PARAMETERS ====================
# Default limits for results
DEFAULT_TOP_N = 10
MAX_TOP_N = 100
MIN_TOP_N = 1

# Date format for parsing
DATE_FORMAT = '%m-%d-%y'
DATE_FORMATS = ['%m-%d-%y', '%Y-%m-%d', '%d-%m-%Y', '%m/%d/%y']

# Currency settings
DEFAULT_CURRENCY = 'INR'
CURRENCY_SYMBOL = '₹'

# ==================== QUERY PATTERNS ====================
# Natural language query patterns
QUERY_PATTERNS = {
    'revenue': r'total.*revenue|revenue|total sales|how much.*sold|sales amount',
    'orders': r'order|orders|purchase|purchases|transaction|transactions',
    'products': r'product|products|item|items|sku|style',
    'category': r'category|categories|type|types|classification',
    'geography': r'state|states|region|regions|location|city|country|ship',
    'inventory': r'inventory|stock|warehouse|storage|available',
    'trends': r'trend|monthly|over time|time series|growth|change',
    'fulfilled': r'fulfilled|delivered|completed|finished|shipped',
    'cancelled': r'cancel|cancelled|cancel|rejection|rejected',
}

# ==================== CACHING ====================
CACHE_ENABLED = True
CACHE_TTL = 3600  # 1 hour in seconds
CACHE_MAX_SIZE = 1000

# ==================== LOGGING ====================
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
LOG_FILE = os.path.join(LOGS_DIR, 'app.log')
LOG_MAX_BYTES = 10485760  # 10MB
LOG_BACKUP_COUNT = 5

# ==================== FEATURES ====================
FEATURES = {
    'natural_language_queries': True,
    'data_export': True,
    'real_time_analysis': True,
    'historical_tracking': True,
    'predictive_analytics': False,  # Future feature
}

# ==================== PAGINATION ====================
PAGINATION_DEFAULT = 20
PAGINATION_MAX = 100

# ==================== TIMEOUT SETTINGS ====================
QUERY_TIMEOUT = 30  # seconds
API_TIMEOUT = 60  # seconds

# ==================== SECURITY ====================
SECRET_KEY = os.environ.get('SECRET_KEY', 'blend360-dev-secret-key')
API_KEY_REQUIRED = os.environ.get('API_KEY_REQUIRED', 'False') == 'True'
ALLOWED_ORIGINS = os.environ.get('ALLOWED_ORIGINS', 'http://localhost:3000,http://localhost:5000').split(',')

# ==================== ANALYTICS ====================
TRACK_QUERIES = True
STORE_RESULTS = True
RESULTS_RETENTION_DAYS = 30

# ==================== COLUMN MAPPINGS ====================
# Map common column names to standardized names
COLUMN_MAPPINGS = {
    'order id': 'Order ID',
    'product': 'Style',
    'category': 'Category',
    'price': 'Amount',
    'quantity': 'Qty',
    'date': 'Date',
    'status': 'Status',
    'state': 'ship-state',
}

# ==================== NUMERICAL PRECISION ====================
DECIMAL_PLACES = 2
PERCENTAGE_DECIMALS = 1

# ==================== APPLICATION CONSTANTS ====================
APP_NAME = 'Retail Insights Assistant'
APP_VERSION = '1.0.0'
APP_AUTHOR = 'Blend360'
APP_DESCRIPTION = 'AI-powered retail sales analysis and insights platform'

# ==================== DEVELOPMENT SETTINGS ====================
if ENV == 'development':
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    API_WORKERS = 1
    CACHE_TTL = 300  # 5 minutes in dev

elif ENV == 'production':
    DEBUG = False
    LOG_LEVEL = 'WARNING'
    API_WORKERS = 4
    CACHE_TTL = 3600  # 1 hour in production
    API_KEY_REQUIRED = True

elif ENV == 'testing':
    DEBUG = True
    LOG_LEVEL = 'DEBUG'
    API_WORKERS = 1
    CACHE_ENABLED = False
    TRACK_QUERIES = False

# ==================== STARTUP INFO ====================
def print_config():
    """Print current configuration."""
    print(f"\n{'='*60}")
    print(f"APP CONFIGURATION - {APP_NAME} v{APP_VERSION}")
    print(f"{'='*60}")
    print(f"Environment: {ENV}")
    print(f"Debug Mode: {DEBUG}")
    print(f"API Host: {API_HOST}:{API_PORT}")
    print(f"Data Directory: {DATA_DIR}")
    print(f"Cache Enabled: {CACHE_ENABLED}")
    print(f"{'='*60}\n")

# ==================== EXPORT ====================
# Configuration variables available for import
CONFIG = {
    'ENV': ENV,
    'DEBUG': DEBUG,
    'DATA_DIR': DATA_DIR,
    'API_HOST': API_HOST,
    'API_PORT': API_PORT,
    'DEFAULT_TOP_N': DEFAULT_TOP_N,
    'CACHE_ENABLED': CACHE_ENABLED,
}
