import socket
import random
import cv2
import numpy as np


HOST = 'localhost'
PORT = 9000
CORRUPTION_PROBABILITY = 0.05
N_MIN = 0
N_MAX = 255
AMOUNT_IMAGES = 15

IMAGE_DIR = 'image/G5SeuPzXBZM.jpg'


def make_noise(data):
    noisy_img = data.copy()
    rows, cols, ch = noisy_img.shape

    for i in range(rows):
        for j in range(cols):
            if random.random() < CORRUPTION_PROBABILITY:
                noisy_img[i, j] = [random.randint(
                    N_MIN, N_MAX) for _ in range(ch)]
    return noisy_img


def send_image():
    img = cv2.imread(IMAGE_DIR, cv2.IMREAD_COLOR)
    for i in range(AMOUNT_IMAGES):
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
        print(f"Connected to server {HOST}:{PORT}")
        noisy_img = make_noise(img)
        _, encoded_img = cv2.imencode('.jpg', noisy_img)
        client.sendall(encoded_img.tobytes())
        client.close()


if __name__ == '__main__':
    send_image()
