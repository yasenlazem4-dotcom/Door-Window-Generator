"""Base class for all components"""

import json
from abc import ABC, abstractmethod

class Component(ABC):
    """Base class for doors and windows"""
    
    def __init__(self, width, height, component_type, thickness=5):
        """
        Initialize a component
        
        Args:
            width: عرض المكون
            height: ارتفاع المكون
            component_type: نوع المكون
            thickness: سمك المكون
        """
        self.width = width
        self.height = height
        self.component_type = component_type
        self.thickness = thickness
        self.coordinates = (0, 0)  # x, y coordinates
    
    def set_position(self, x, y):
        """تحديد موقع المكون"""
        self.coordinates = (x, y)
    
    def scale(self, factor):
        """تكبير أو تصغير المكون"""
        self.width *= factor
        self.height *= factor
        self.thickness *= factor
    
    @abstractmethod
    def get_properties(self):
        """الحصول على خصائص المكون"""
        pass
    
    def __repr__(self):
        return f"{self.__class__.__name__}(width={self.width}, height={self.height}, type={self.component_type})"
