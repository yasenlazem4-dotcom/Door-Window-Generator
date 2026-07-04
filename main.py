"""Main module for Door-Window-Generator"""

from components.doors import Door
from components.windows import Window
from utils.helpers import load_config, calculate_area

def main():
    """
    Main function to demonstrate the library
    """
    print("="*50)
    print("مرحباً بك في Door-Window-Generator")
    print("="*50)
    
    # تحميل الإعدادات
    config = load_config()
    
    # إنشاء أبواب
    print("\n--- إنشاء الأبواب ---")
    door1 = Door(width=100, height=200, door_type='single')
    door1.set_position(0, 0)
    print(f"الباب 1: {door1}")
    print(f"الخصائص: {door1.get_properties()}")
    print(f"النوع: {door1.get_door_info()}")
    
    door2 = Door(width=200, height=200, door_type='double')
    door2.set_position(150, 0)
    print(f"\nالباب 2: {door2}")
    print(f"الخصائص: {door2.get_properties()}")
    print(f"النوع: {door2.get_door_info()}")
    
    # إنشاء شبابيك
    print("\n--- إنشاء الشبابيك ---")
    window1 = Window(width=120, height=100, window_type='single')
    window1.set_position(0, 250)
    print(f"الشباك 1: {window1}")
    print(f"الخصائص: {window1.get_properties()}")
    print(f"النوع: {window1.get_window_info()}")
    
    window2 = Window(width=100, height=100, window_type='circular')
    window2.set_position(200, 250)
    print(f"\nالشباك 2: {window2}")
    print(f"الخصائص: {window2.get_properties()}")
    print(f"النوع: {window2.get_window_info()}")
    
    # اختبار التكبير والتصغير
    print("\n--- اختبار التكبير ---")
    door1.scale(1.5)
    print(f"الباب 1 بعد التكبير: {door1.get_properties()}")
    
    print("\n" + "="*50)
    print("انتهى العرض التوضيحي!")
    print("="*50)

if __name__ == '__main__':
    main()
