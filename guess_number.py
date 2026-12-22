# AI 生成的最简代码示例：猜数字小游戏
# 对话提示词：请用 Python 写一个猜数字小游戏。程序随机生成 1~100 的整数，
# 用户输入猜测数字，程序提示“太大”或“太小”，直到猜中并统计次数。
import random

random.seed(2026)  # 固定随机种子，便于重复测试
secret = random.randint(1, 100)
attempts = 0

print("我想好了一个 1~100 之间的整数，来猜猜看吧！")
while True:
    guess = int(input("请输入你猜的数字（1-100）: "))
    attempts += 1
    if guess < secret:
        print("太小了，再试试！")
    elif guess > secret:
        print("太大了，再试试！")
    else:
        print(f"恭喜你，猜对了！答案就是 {secret}，你一共猜了 {attempts} 次。")
        break
