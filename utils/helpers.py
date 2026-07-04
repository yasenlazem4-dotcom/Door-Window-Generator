"""Helper functions"""

import json
import os
import math

def load_config(config_path='config/defaults.json'):
    """
    Load configuration from JSON file
    
    Args:
        config_path: مسار ملف الإعدادات
    
    Returns:
        dict: قاموس الإعدادات
    """
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"تحذير: لم يتم العثور على ملف الإعدادات في {config_path}")
        return {}

def calculate_area(width, height, shape='rectangle'):
    """
    Calculate area based on shape
    
    Args:
        width: العرض
        height: الارتفاع
        shape: شكل المساحة (rectangle, circle)
    
    Returns:
        float: المساحة
    """
    if shape == 'rectangle':
        return width * height
    elif shape == 'circle':
        return math.pi * (width / 2) ** 2
    else:
        raise ValueError(f"شكل غير معروف: {shape}")

def validate_dimensions(width, height, min_width=10, min_height=10):
    """
    Validate component dimensions
    
    Args:
        width: العرض
        height: الارتفاع
        min_width: الحد الأدنى للعرض
        min_height: الحد الأدنى للارتفاع
    
    Returns:
        bool: هل الأبعاد صحيحة
    """
    return width >= min_width and height >= min_height
