import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/fukuisakuya/SpicyChickenCurry/ros2_ws/src/boccia/install/boccia_manipulation'
