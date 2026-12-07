import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/fukuisakuya/SpicyChickenCurry/install/crane_x7_examples_py'
