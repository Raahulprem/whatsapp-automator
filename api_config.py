#!/usr/bin/env python3
"""
API Configuration and Environment Setup
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
API_CONFIG = {
    "host": os.getenv("API_HOST", "0.0.0.0"),
    "port": int(os.getenv("API_PORT", 8000)),
    "api_key": os.getenv("WHATSAPP_API_KEY", "your-secret-api-key-here"),
    "debug": os.getenv("DEBUG", "false").lower() == "true",
    "reload": os.getenv("RELOAD", "true").lower() == "true",
}

# WhatsApp Configuration
WHATSAPP_CONFIG = {
    "profile_cache": os.getenv("ENABLE_PROFILE_CACHE", "true").lower() == "true",
    "headless": os.getenv("HEADLESS", "false").lower() == "true",
    "timeout": int(os.getenv("TIMEOUT", 30)),
}

# Queue Configuration
QUEUE_CONFIG = {
    "max_size": int(os.getenv("MAX_QUEUE_SIZE", 1000)),
    "cleanup_interval": int(os.getenv("CLEANUP_INTERVAL", 3600)),  # seconds
    "retry_attempts": int(os.getenv("RETRY_ATTEMPTS", 3)),
}

# Security Configuration
SECURITY_CONFIG = {
    "cors_origins": os.getenv("CORS_ORIGINS", "*").split(","),
    "rate_limit": os.getenv("RATE_LIMIT", "100/minute"),
    "require_https": os.getenv("REQUIRE_HTTPS", "false").lower() == "true",
}