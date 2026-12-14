import cv2
import numpy as np
import time

cap = cv2.VideoCapture(0)
time.sleep(2)


#capture empty background
print("Capturing background...")
background = None
for i in range(60):
    ret, background = cap.read()
if not ret:
    print("Failed")
    cap.release()
    exit()


background = np.flip(background, axis=1)
print("Background captured. Step in with bright red cloth")
