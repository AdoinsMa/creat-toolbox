"""
Creat - 创意工具箱
一个简单实用的 Python 创意工具集合
"""

import sys
import random
import string
import time

# 修复 Windows GBK 终端 emoji 编码问题
sys.stdout.reconfigure(encoding="utf-8")


def random_color():
    """生成随机 HEX 颜色码"""
    color = "#" + "".join(random.choices("0123456789ABCDEF", k=6))
    print(f"\n🎨 随机颜色: {color}")
    print(f"   RGB: ({int(color[1:3], 16)}, {int(color[3:5], 16)}, {int(color[5:7], 16)})")
    return color


def password_generator():
    """生成安全随机密码"""
    try:
        length = int(input("\n请输入密码长度 (默认 16): ") or "16")
    except ValueError:
        length = 16

    chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
    password = "".join(random.choices(chars, k=length))
    print(f"\n🔐 生成的密码: {password}")
    return password


def reverse_text():
    """反转输入的文字"""
    text = input("\n请输入要反转的文字: ")
    reversed_text = text[::-1]
    print(f"🔄 反转结果: {reversed_text}")
    return reversed_text


def countdown_timer():
    """简单倒计时器"""
    try:
        seconds = int(input("\n请输入倒计时秒数: ") or "10")
    except ValueError:
        seconds = 10

    print(f"\n⏰ 倒计时 {seconds} 秒开始...")
    for i in range(seconds, 0, -1):
        print(f"   {i}...", end="\r")
        time.sleep(1)
    print("\n🎉 时间到！")


def main():
    """主菜单"""
    menu = {
        "1": ("随机颜色生成器", random_color),
        "2": ("密码生成器", password_generator),
        "3": ("文字反转", reverse_text),
        "4": ("倒计时器", countdown_timer),
    }

    while True:
        print("\n" + "=" * 40)
        print("🎨 欢迎使用 Creat 创意工具箱！")
        print("=" * 40)
        for key, (name, _) in menu.items():
            print(f"  {key}. {name}")
        print("  0. 退出")
        print("-" * 40)

        choice = input("请选择功能: ").strip()

        if choice == "0":
            print("\n👋 再见！")
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("\n❌ 无效选择，请重新输入！")


if __name__ == "__main__":
    main()
