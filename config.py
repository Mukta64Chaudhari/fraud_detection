"""
Central configuration for the fraud detection system.
All settings configurable through the .env file.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Random seed for reproducibility
RANDOM_SEED = 42

# ============================
# API SECURITY
# ============================
API_KEY = os.getenv("API_KEY", "demo-api-key-change-in-production")
ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "admin-api-key-change-in-production")
ALLOW_DEMO_MODE = os.getenv("ALLOW_DEMO_MODE", "false").lower() == "true"


def check_api_security():
    """Prevent accidentally running demo keys in real deployment."""
    if not ALLOW_DEMO_MODE:
        if API_KEY == "demo-api-key-change-in-production":
            print("=" * 60)
            print("ERROR: Running with DEMO API KEY in non-demo mode!")
            print("Fix by either:")
            print(" 1. Set ALLOW_DEMO_MODE=true in .env")
            print(" 2. Or change API_KEY/ADMIN_API_KEY to real values")
            print("=" * 60)
            sys.exit(1)


# ============================
# FEATURE STORE CONFIG
# ============================
FEATURE_STORE_TYPE = os.getenv("FEATURE_STORE_TYPE", "sqlite")  # 'redis' or 'sqlite'
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# ============================
# MODEL CONFIGURATION
# ============================
MODEL_DIR = os.getenv("MODEL_DIR", "models")
MODEL_VERSION = os.getenv("MODEL_VERSION", "v1")

TEXT_VECTORIZER_PATH = f"{MODEL_DIR}/text_vectorizer_{MODEL_VERSION}.pkl"
TEXT_MODEL_PATH = f"{MODEL_DIR}/text_model_{MODEL_VERSION}.pkl"
TX_MODEL_PATH = f"{MODEL_DIR}/tx_model_{MODEL_VERSION}.pkl"
TX_SHAP_EXPLAINER_PATH = f"{MODEL_DIR}/tx_shap_explainer_{MODEL_VERSION}.pkl"
MODEL_METADATA_PATH = f"{MODEL_DIR}/model_metadata.json"

# ============================
# DATA PATHS (TRAINING OUTPUT)
# ============================
SMS_TRAIN_PATH = "data/sms_train.csv"
TX_TRAIN_PATH = "data/tx_train.csv"
DEMO_STREAMS_PATH = "data/demo_streams.json"

# ============================
# DATABASE
# ============================
DB_PATH = os.getenv("DB_PATH", "data/fraud_detection.db")

# ============================
# API SETTINGS
# ============================
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# ============================
# RISK THRESHOLDS
# ============================
class Thresholds:
    BLOCK = float(os.getenv("THRESHOLD_BLOCK", "0.90"))
    STEPUP = float(os.getenv("THRESHOLD_STEPUP", "0.70"))
    WARN = float(os.getenv("THRESHOLD_WARN", "0.40"))


# ============================
# FUSION CONFIG
# ============================
FUSION_MODE = os.getenv("FUSION_MODE", "weighted")  # 'weighted' or 'multiplicative'

FUSION_WEIGHTS = {
    "text": float(os.getenv("FUSION_WEIGHT_TEXT", "0.30")),
    "url": float(os.getenv("FUSION_WEIGHT_URL", "0.25")),
    "tx": float(os.getenv("FUSION_WEIGHT_TX", "0.35")),
    "call": float(os.getenv("FUSION_WEIGHT_CALL", "0.10")),
}

# Normalize weights
weight_sum = sum(FUSION_WEIGHTS.values())
FUSION_WEIGHTS = {k: v / weight_sum for k, v in FUSION_WEIGHTS.items()}

# ============================
# PROTECTION SETTINGS
# ============================
MAX_OVERRIDES_24H = 3
RATE_LIMIT_PER_MINUTE = int(os.getenv("RATE_LIMIT_PER_MINUTE", "100"))

# ============================
# URL CHECKING SETTINGS
# ============================
SUSPICIOUS_TLDS = [".tk", ".ml", ".ga", ".cf", ".gq", ".xyz", ".top", ".pw"]
URL_SHORTENERS = ["bit.ly", "tinyurl.com", "goo.gl", "ow.ly", "t.co", "short.link", "cutt.ly"]

# ============================
# LOGGING
# ============================
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

# ============================
# STREAMLIT PORTS
# ============================
CUSTOMER_UI_PORT = 8501
ANALYST_UI_PORT = 8502

# ============================
# FEATURE ENGINEERING SCHEMA
# ============================
FEATURE_COLS = [
    'amount',
    'log_amount',
    'hour',
    'day_of_week',
    'is_weekend',
    'is_night',

    'cnt_1h',
    'cnt_24h',
    'sum_24h',
    'avg_30d',
    'amount_ratio_to_avg',

    'hours_since_last_tx',

    'is_new_merchant',
    'is_new_device',
    'is_foreign_merchant',

    'unique_devices_30d',
    'unique_merchants_30d',
    'geo_distance',

    'channel_encoded'
]

# DEFAULT VALUES for missing features (CRITICAL for mapping & inference)
FEATURE_DEFAULTS = {
    'amount': 1000.0,
    'log_amount': 6.9,
    'hour': 12,
    'day_of_week': 3,
    'is_weekend': 0,
    'is_night': 0,

    'cnt_1h': 0.0,
    'cnt_24h': 0.0,
    'sum_24h': 0.0,

    'avg_30d': 2000.0,
    'amount_ratio_to_avg': 0.5,

    'hours_since_last_tx': 24.0,

    'is_new_merchant': 1.0,
    'is_new_device': 0.0,
    'is_foreign_merchant': 0.0,

    'unique_devices_30d': 1.0,
    'unique_merchants_30d': 5.0,

    'geo_distance': 0.0,
    'channel_encoded': 0.0
}
