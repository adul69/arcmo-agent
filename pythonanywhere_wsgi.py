# WSGI configuration for PythonAnywhere
# This file contains the WSGI configuration required to serve up your
# web application at https://Adul69.pythonanywhere.com/

import sys

# Add your project directory to the sys.path
project_home = '/home/Adul69/arcmo-agent'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variables
import os
os.environ['FLASK_ENV'] = 'production'
os.environ['DEMO_MODE'] = 'true'

# Import your Flask app
from app import app as application
