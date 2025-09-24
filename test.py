import cv2
import numpy as np
import time
import subprocess
import datetime
from collections import defaultdict

# ============ 抽卡偵測部分 ============ #
# 載入模板（你提供的五顆星圖）
template = cv2.imread("5star.png", cv2.IMREAD_COLOR)
template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
w, h = template_gray.shape[::-1]

def tap():
    subprocess.run(["adb", "shell", "input", "tap", "1400", "1000"])
    time.sleep(0.2)
    subprocess.run(["adb", "shell", "input", "tap", "1100", "700"])
    time.sleep(0.1)
    a=10
    while a:
        subprocess.run(["adb", "shell", "input", "tap", "1700", "80"])
        a=a-1
        time.sleep(0.02)
    time.sleep(1)

def adb_screenshot():
    """從 adb 截圖並回傳 OpenCV 圖片"""
    result = subprocess.run(["adb", "exec-out", "screencap", "-p"], stdout=subprocess.PIPE)
    img_array = np.frombuffer(result.stdout, np.uint8)
    img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
    return img

def count_5stars(img, save=True):
    """計算截圖中出現幾次5星圖案，並存檔"""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 模板比對
    res = cv2.matchTemplate(gray, template_gray, cv2.TM_CCOEFF_NORMED)
    threshold = 0.75
    loc = np.where(res >= threshold)

    # 避免重複計算
    points = []
    for pt in zip(*loc[::-1]):
        if not any(abs(pt[0] - x) < w / 2 and abs(pt[1] - y) < h / 2 for (x, y) in points):
            points.append(pt)

    # 存圖 (帶時間戳)
    if save:
        if len(points)>=3:
            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot{ts}.png"
            cv2.imwrite(filename, img)
        #print(f"已存檔：{filename}")


    return len(points)
    

# ============ 主流程 ============ #
stats = defaultdict(int)   # 統計各種情況 0,1,2,3,4,5
total_draws = 0            # 總抽數

while True:
    tap()
    img = adb_screenshot()
    count = count_5stars(img, save=True)
    total_draws += 1
    stats[count] += 1

    print(f"[第 {total_draws} 抽] 偵測到 {count} 個 5星")
    if total_draws%10==0:
        print("\n===== 抽卡統計 =====")
        for i in range(6):  # 0~5 個 5星
            cnt = stats[i]
            percent = (cnt / total_draws * 100) if total_draws > 0 else 0
            print(f"{i} 個 5星: {cnt} 次, {percent:.2f}%")
        print(f"總抽數: {total_draws}")
    if count >= 4:  # 這裡可以改成 >=3
        print(f"🎉 抽到超過 {count} 個5星，停止")
        break


# ============ 統計結果 ============ #
print("\n===== 抽卡統計 =====")
for i in range(6):  # 0~5 個 5星
    cnt = stats[i]
    percent = (cnt / total_draws * 100) if total_draws > 0 else 0
    print(f"{i} 個 5星: {cnt} 次, {percent:.2f}%")
print(f"總抽數: {total_draws}")
