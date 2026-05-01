import logging
import os
import torch
from silero import silero_tts
from silero_stress import load_accentor
from .config import Settings

logger = logging.getLogger(__name__)

# Глобальный state для моделей
_models: dict = {}
_accentor = None


def load_models(cfg: Settings) -> None:
    """Загрузка моделей Silero в глобальный state"""
    global _models, _accentor
    
    # CPU-оптимизации
    is_cpu = cfg.device == "cpu"
    if is_cpu:
        threads = cfg.torch_threads
        if threads == 0:
            threads = os.cpu_count() or 4
            logger.info(f"CPU-режим: авто-определение ({threads} потоков), JIT={cfg.jit_compile}")
        else:
            logger.info(f"CPU-режим: {threads} потоков, JIT={cfg.jit_compile}")
        torch.set_num_threads(threads)
        torch.set_num_interop_threads(max(1, threads // 2))
    
    device = torch.device(cfg.device)
    logger.info(f"Загрузка модели Silero {cfg.model} на {device}...")
    
    # Загрузка модели (speaker=конфигурация модели)
    model, _ = silero_tts(language='ru', speaker=cfg.model)
    model.to(device)  # .to() работает in-place для Silero моделей
    # .eval() не поддерживается — модель всегда в режиме инференса
    
    _models = {
        'model': model,
        'device': device,
        'sample_rate': cfg.sample_rate
    }
    
    # Загрузка стресс-модели
    logger.info("Загрузка silero-stress...")
    _accentor = load_accentor(lang='ru')
    
    logger.info("Модели успешно загружены device=%s", cfg.device)


def get_model():
    """Получить модель из глобального state"""
    if 'model' not in _models:
        raise RuntimeError("Модели не загружены. Вызовите load_models() при старте.")
    return _models['model'], _models['device']


def get_accentor():
    """Получить стресс-модель"""
    if _accentor is None:
        raise RuntimeError("Стресс-модель не загружена. Вызовите load_models() при старте.")
    return _accentor
