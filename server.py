import socket
import cv2
import numpy as np


HOST = 'localhost'
PORT = 9000
BUFFER_SIZE = 4096
IMAGE_DIR = 'result/image'
AMOUNT_IMAGES = 15


def recovery(images):
    decoded_images = []
    for i, img_bytes in enumerate(images):
        nparr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        decoded_images.append(img)
    imgs_float = [img.astype(np.float32) for img in decoded_images]
    avg_img = np.mean(imgs_float, axis=0)
    restored_img = np.clip(avg_img, 0, 255).astype(np.uint8)
    return restored_img



def listen_for_client():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    corrupted_images = []

    image_index = 1
    while image_index <= AMOUNT_IMAGES:
        client_socket, client_address = server.accept()
        print(f"Connection from {client_address} has been established.")
        file = open(IMAGE_DIR + f"_corrupted{image_index}.jpg", 'wb')
        data = client_socket.recv(BUFFER_SIZE)

        img_bytes = bytearray()
        img_bytes.extend(data)

        while data:
            file.write(data)
            data = client_socket.recv(BUFFER_SIZE)
            img_bytes.extend(data)
        
        corrupted_images.append(img_bytes)

        file.close()
        print(f"Image {image_index} received and saved.")
        image_index += 1

    return corrupted_images


if __name__ == '__main__':
    images = listen_for_client()
    recovered_image = recovery(images)
    cv2.imwrite(IMAGE_DIR + "_recovered.jpg", recovered_image)