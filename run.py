#!/usr/bin/env python3
"""Запуск Silero TTS сервиса фиксированного порта (8001)"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import create_app
import uvicorn

app = create_app()

if __name__ == "__main__":
    print("Запуск Silero TTS API на http://0.0.0.0:8001")
    uvicorn.run(app, host="0.0.0.0", port=8001, log_level="info")
