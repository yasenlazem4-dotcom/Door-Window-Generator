"""Window component"""

from .base import Component
import math

class Window(Component):
    """Window component class"""
    
    WINDOW_TYPES = ['single', 'double', 'circular', 'sliding']
    
    def __init__(self, width=120, height=100, window_type='single', thickness=3):
        """
        Initialize a window
        
        Args:
            width: عرض الشباك
            height: ارتفاع الشباك
            window_type: نوع الشباك (single, double, circular, sliding)
            thickness: سمك الشباك
        """
        if window_type not in self.WINDOW_TYPES:
            raise ValueError(f"نوع الشباك يجب أن يكون من: {self.WINDOW_TYPES}")
        
        super().__init__(width, height, window_type, thickness)
    
    def get_properties(self):
        """الحصول على خصائص الشباك"""
        if self.component_type == 'circular':
            area = math.pi * (self.width / 2) ** 2
        else:
            area = self.width * self.height
        
        return {
            'type': 'شباك',
            'window_type': self.component_type,
            'width': self.width,
            'height': self.height,
            'thickness': self.thickness,
            'position': self.coordinates,
            'area': area
        }
    
    def get_window_info(self):
        """الحصول على معلومات الشباك"""
        window_names = {
            'single': 'شباك مفرد',
            'double': 'شباك مزدوج',
            'circular': 'شباك دائري',
            'sliding': 'شباك منزلق'
        }
        return window_names.get(self.component_type, 'شباك مجهول')
