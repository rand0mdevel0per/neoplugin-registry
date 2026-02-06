#!/usr/bin/env python3
"""
validate_entry.py - 验证插件 entry 文件

检查插件 entry 的格式和必填字段
"""

import json
import sys
from pathlib import Path


def validate_entry(entry_file: Path) -> bool:
    """验证单个 entry 文件"""
    print(f"🔍 验证: {entry_file.name}")

    try:
        with open(entry_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"  ❌ JSON 解析失败: {e}")
        return False

    # 检查必填字段
    required_fields = [
        "name", "type", "version", "description",
        "author", "repository", "license"
    ]

    errors = []
    for field in required_fields:
        if field not in data or not data[field]:
            errors.append(f"缺少必填字段: {field}")

    # 检查类型
    if data.get("type") not in ["plugin", "lib"]:
        errors.append("type 必须是 'plugin' 或 'lib'")

    if errors:
        print(f"  ❌ 验证失败:")
        for error in errors:
            print(f"    - {error}")
        return False

    print(f"  ✅ 验证通过")
    return True


def main():
    if len(sys.argv) < 2:
        print("用法: python validate_entry.py <entry文件...>")
        sys.exit(1)

    all_valid = True
    for file_path in sys.argv[1:]:
        path = Path(file_path)
        if not path.exists():
            continue
        if not validate_entry(path):
            all_valid = False

    sys.exit(0 if all_valid else 1)


if __name__ == "__main__":
    main()
