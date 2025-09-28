import random
import cv2
import numpy as np


def mse(img1, img2):
    return np.mean((img1.astype(np.float32) - img2.astype(np.float32)) ** 2)

if __name__ == '__main__':
    clean_image = cv2.imread("image/G5SeuPzXBZM.jpg", cv2.IMREAD_COLOR)
    recovered_image = cv2.imread(
        "result/image_recovered.jpg", cv2.IMREAD_COLOR)
    corrupted_images = []
    for i in range(15):
        corrupted_image = cv2.imread(
            f"result/image_corrupted{i+1}.jpg", cv2.IMREAD_COLOR)
        corrupted_images.append(corrupted_image)

    print(f"Дисперсия между чистым и восстановленным изображением: {mse(clean_image, recovered_image):.2f} СКО: {mse(clean_image, recovered_image)**0.5:.2f}")

    deviations = []
    for i, img in enumerate(corrupted_images):
        deviation = np.mean((img.astype(np.float32) - clean_image.astype(np.float32) )** 2)
        deviations.append(deviation)

    print(f"Среднее отклонение по всем искаженными изображениям: {np.mean(deviations):.2f} СКО: {np.mean(deviations)**0.5:.2f}")
