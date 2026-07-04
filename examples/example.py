"""Examples of using Door-Window-Generator"""

import sys
sys.path.insert(0, '..')

from components.doors import Door
from components.windows import Window

def example_basic_usage():
    """
    Example 1: الاستخدام الأساسي
    """
    print("مثال 1: الاستخدام الأساسي")
    print("-" * 40)
    
    # إنشاء باب بسيط
    door = Door(width=100, height=200, door_type='single')
    print(f"تم إنشاء: {door}")
    print(f"الخصائص: {door.get_properties()}")
    print()

def example_multiple_components():
    """
    Example 2: إنشاء عدة مكونات
    """
    print("مثال 2: إنشاء عدة مكونات")
    print("-" * 40)
    
    # أنواع مختلفة من الأبواب
    doors = [
        Door(width=100, height=200, door_type='single'),
        Door(width=200, height=200, door_type='double'),
        Door(width=150, height=200, door_type='sliding')
    ]
    
    print("الأبواب:")
    for i, door in enumerate(doors, 1):
        print(f"  {i}. {door.get_door_info()} - المساحة: {door.get_properties()['area']}")
    print()

def example_positioning():
    """
    Example 3: تحديد المواقع
    """
    print("مثال 3: تحديد المواقع")
    print("-" * 40)
    
    door = Door(width=100, height=200, door_type='single')
    window = Window(width=120, height=100, window_type='double')
    
    # تحديد المواقع
    door.set_position(10, 20)
    window.set_position(150, 50)
    
    print(f"موقع الباب: {door.coordinates}")
    print(f"موقع الشباك: {window.coordinates}")
    print()

def example_scaling():
    """
    Example 4: التكبير والتصغير
    """
    print("مثال 4: التكبير والتصغير")
    print("-" * 40)
    
    door = Door(width=100, height=200, door_type='double')
    print(f"الحجم الأصلي: {door.get_properties()['width']} x {door.get_properties()['height']}")
    
    # تكبير بمعامل 1.5
    door.scale(1.5)
    print(f"بعد التكبير بـ 1.5: {door.get_properties()['width']} x {door.get_properties()['height']}")
    
    # تصغير بمعامل 0.5
    door.scale(0.5)
    print(f"بعد التصغير بـ 0.5: {door.get_properties()['width']} x {door.get_properties()['height']}")
    print()

if __name__ == '__main__':
    print("="*40)
    print("أمثلة استخدام Door-Window-Generator")
    print("="*40)
    print()
    
    example_basic_usage()
    example_multiple_components()
    example_positioning()
    example_scaling()
    
    print("="*40)
    print("انتهت جميع الأمثلة!")
    print("="*40)
