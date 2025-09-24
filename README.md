# Auto Gacha Detector for BrownDust II

This project is a simple automation tool I built while playing **BrownDust II**.  
The game allows unlimited rerolls until you are satisfied with your gacha result, so I wrote this script to **automatically detect how many 5★ characters appear**.  
It saves time by eliminating the need to manually check every pull.

---

## ✨ Features
- Automates taps via **ADB** to perform gacha pulls.
- Captures screenshots from your device in real time.
- Uses **OpenCV template matching** to detect the 5★ character icon.
- Prevents double-counting with position-based filtering.
- Auto-stops when the detected number of 5★ characters exceeds a chosen threshold.
- Keeps track of reroll statistics (0–5 five-star counts, percentages, total pulls).
- Optionally saves screenshots when good pulls (≥3 five-stars) are detected.

---

## ⚙️ Requirements
- Python 3.8+
- ADB installed and connected to your Android device
- The following Python packages:
  ```bash
  pip install opencv-python numpy
    ```

## 🚀 Usage
1. Connect your Android device to PC via USB and enable USB debugging.

2. Place a 5star.png template image in the project directory.

3. Run the script:
    ```bash
    pip install opencv-python numpy
    ```


4. The program will:
    - Perform gacha pulls automatically
    - Detect and count the number of 5★ units
    - Print statistics every 10 pulls
    - Stop once a high-rarity roll is detected (default: ≥4 five-stars)


## 📊 Example Output
```bash
        [第 12 抽] 偵測到 2 個 5星
        [第 13 抽] 偵測到 0 個 5星
        [第 14 抽] 偵測到 4 個 5星
        🎉 抽到超過 4 個5星，停止
    
        ===== 抽卡統計 =====
        0 個 5星: 8 次, 61.54%
        1 個 5星: 3 次, 23.08%
        2 個 5星: 1 次, 7.69%
        4 個 5星: 1 次, 7.69%
        總抽數: 13
```



