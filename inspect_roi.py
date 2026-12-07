import cv2
import os

names = [f for f in os.listdir("data/light_check") if f.lower().endswith(".jpg")]
for name in names:
    path = os.path.join("data/light_check", name)
    img = cv2.imread(path)
    if img is not None:
        img = cv2.resize(img, (960, 1280))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        print("图片大小：", gray.shape)
        _, mask = cv2.threshold(gray, 140, 255, cv2.THRESH_BINARY_INV)
        contours,_ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        largest = max(contours, key = cv2.contourArea)
        x, y, w, h = cv2.boundingRect(largest)

        rx, ry = x, y
        roi = gray[y: y + h, x: x + w]
        ret, binary = cv2.threshold(roi, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
        contours, hierarchy = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        valid_contours = [cnt for cnt in contours if cv2.contourArea(cnt) >= 50]
        count = len(valid_contours)
        for cnt in valid_contours:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(img, (rx + x, ry + y), (rx + x + w, ry + y + h), (0, 250, 0), 2)
        file = f'0_{name}'
        path2 = os.path.join("data/light_check", file)
        cv2.imwrite(path2, img)
        print("框数量：", count)
    else:
        print("读取失败")