#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""测试应用是否能正常启动"""

import sys
import os
import io

# 设置输出编码
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 50)
print("测试应用启动...")
print("=" * 50)

# 检查必要的模块
print("\n1. 检查模块导入...")
try:
    import streamlit as st
    print(f"   ✓ Streamlit {st.__version__} 已安装")
except ImportError as e:
    print(f"   ✗ Streamlit 导入失败: {e}")
    sys.exit(1)

try:
    import yfinance as yf
    print(f"   ✓ yfinance 已安装")
except ImportError as e:
    print(f"   ✗ yfinance 导入失败: {e}")
    sys.exit(1)

try:
    import pandas as pd
    print(f"   ✓ pandas {pd.__version__} 已安装")
except ImportError as e:
    print(f"   ✗ pandas 导入失败: {e}")
    sys.exit(1)

# 检查 app.py 文件
print("\n2. 检查 app.py 文件...")
if os.path.exists("app.py"):
    print("   ✓ app.py 文件存在")
    file_size = os.path.getsize("app.py")
    print(f"   ✓ 文件大小: {file_size} 字节")
else:
    print("   ✗ app.py 文件不存在！")
    sys.exit(1)

# 尝试编译 app.py
print("\n3. 检查 app.py 语法...")
try:
    with open("app.py", "r", encoding="utf-8") as f:
        code = f.read()
    compile(code, "app.py", "exec")
    print("   ✓ app.py 语法正确")
except SyntaxError as e:
    print(f"   ✗ app.py 语法错误: {e}")
    sys.exit(1)
except Exception as e:
    print(f"   ✗ 读取 app.py 失败: {e}")
    sys.exit(1)

# 尝试导入 app.py 的主要函数
print("\n4. 测试应用模块导入...")
try:
    # 创建一个测试环境
    import importlib.util
    spec = importlib.util.spec_from_file_location("app", "app.py")
    if spec is None:
        print("   ✗ 无法创建模块规范")
        sys.exit(1)
    print("   ✓ 模块规范创建成功")
except Exception as e:
    print(f"   ✗ 模块导入测试失败: {e}")
    print("   (这可能是正常的，因为 Streamlit 应用需要特殊环境)")

print("\n" + "=" * 50)
print("测试完成！如果以上都显示 ✓，应用应该可以正常运行。")
print("=" * 50)
print("\n请运行以下命令启动应用：")
print("  python -m streamlit run app.py")
print("\n或者双击 '启动应用.bat' 文件")

print("\n5. 独立分配功能测试...")
try:
    import importlib.util
    spec = importlib.util.spec_from_file_location("app", "app.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    r = mod.allocate_funds_independently(1000, 0.5, 2000, 0.1)
    assert abs(r["QLD金额"] - 500.00) <= 0.01
    assert abs(r["IBIT金额"] - 200.00) <= 0.01
    assert abs(r["期望合计"] - 700.00) <= 0.01
    r2 = mod.allocate_funds_independently(1234.56, 0.33, 6543.21, 0.67)
    expected_sum = round(1234.56*0.33 + 6543.21*0.67, 2)
    assert abs(r2["期望合计"] - expected_sum) <= 0.01
    assert abs(r2["合计"] - r2["期望合计"]) <= 0.01
    print("   ✓ 独立分配计算正确，验证通过")
except AssertionError as e:
    print(f"   ✗ 独立分配计算验证失败: {e}")
    sys.exit(1)
except Exception as e:
    print(f"   ✗ 独立分配测试异常: {e}")
    sys.exit(1)
