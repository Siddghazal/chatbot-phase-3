#!/usr/bin/env python3
"""
Temporary startup script to handle compatibility issues with older SQLModel and newer Python
"""

import warnings
import datetime

# Monkey patch datetime to handle deprecation warning
original_utcnow = datetime.datetime.utcnow

def patched_utcnow():
    """Patched version of utcnow that uses the new recommended approach"""
    return datetime.datetime.now(datetime.timezone.utc)

# Apply the patch before importing models
datetime.datetime.utcnow = patched_utcnow

# Suppress warnings
warnings.filterwarnings('ignore', category=DeprecationWarning)

try:
    import uvicorn
    from src.api.main import app

    print("Server starting on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server")

    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        reload=True,
        log_level="info"
    )
except Exception as e:
    print(f"Error starting server: {e}")
    import traceback
    traceback.print_exc()