# utils.py
import logging
import json
import os
import requests
import time

from user_dashboard.config import Config

def load_config():
    """Load configuration from environment variables"""
    config = Config()
    config.load()
    return config

def get_external_api_data(url):
    """Make GET request to external API and return response data"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logging.error(f"Failed to fetch data from {url}: {e}")
        return None

def get_local_data(file_path):
    """Load data from local JSON file"""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def wait_for_file(file_path, timeout=30):
    """Wait for file to be created or updated"""
    start_time = time.time()
    while True:
        if os.path.exists(file_path):
            return
        if time.time() - start_time > timeout:
            raise TimeoutError(f"File {file_path} not found within {timeout} seconds")
        time.sleep(1)