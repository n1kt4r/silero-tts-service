#!/usr/bin/env python3
"""Запуск Silero TTS сервиса"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import create_app
import uvicorn

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    print(f'Запуск Silero TTS API на порту {port}')
    uvicorn.run(app, host='0.0.0.0', port=port, log_level='info')
