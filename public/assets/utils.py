import logging
import datetime
import os

from user_dashboard.config import config

logger = logging.getLogger(__name__)

def get_current_datetime():
    """
    Returns the current date and time.
    """
    return datetime.datetime.now()

def get_last_updated():
    """
    Returns the date and time when the application was last updated.
    """
    try:
        with open(config['database']['last_updated_file'], 'r') as f:
            return datetime.datetime.fromtimestamp(float(f.read()))
    except (FileNotFoundError, ValueError):
        return None

def update_last_updated():
    """
    Updates the last updated timestamp in the database.
    """
    with open(config['database']['last_updated_file'], 'w') as f:
        f.write(str(int(datetime.datetime.now().timestamp())))

def is_production_environment():
    """
    Returns True if the application is running in a production environment.
    """
    return os.environ.get('ENV') == 'production'