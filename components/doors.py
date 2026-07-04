"""Door component"""

from .base import Component

class Door(Component):
    """Door component class"""
    
    DOOR_TYPES = ['single', 'double', 'sliding', 'folding']
    
    def __init__(self, width=100, height=200, door_type='single', thickness=5):
        """
        Initialize a door
        
        Args:
            width: عرض الباب
            height: ارتفاع الباب
            door_type: نوع الباب (single, double, sliding, folding)
            thickness: سمك الباب
        """
        if door_type not in self.DOOR_TYPES:
            raise ValueError(f"نوع الباب يجب أن يكون من: {self.DOOR_TYPES}")
        
        super().__init__(width, height, door_type, thickness)
    
    def get_properties(self):
        """الحصول على خصائص الباب"""
        return {
            'type': 'باب',
            'door_type': self.component_type,
            'width': self.width,
            'height': self.height,
            'thickness': self.thickness,
            'position': self.coordinates,
            'area': self.width * self.height
        }
    
    def get_door_info(self):
        """الحصول على معلومات الباب"""
        door_names = {
            'single': 'باب مفرد',
            'double': 'باب مزدوج',
            'sliding': 'باب منزلق',
            'folding': 'باب قابل للطي'
        }
        return door_names.get(self.component_type, 'باب مجهول')
