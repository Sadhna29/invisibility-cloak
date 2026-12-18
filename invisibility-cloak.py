import cv2
import numpy as np
import time

#begin video capture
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


while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    frame = np.flip(frame, axis=1)

    #convert colour to hsv format
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    #combine both red masks
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)

    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    red_mask = mask1 + mask2

    kernel = np.ones((3, 3), np.uint8)
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernel, iterations=2)
    red_mask = cv2.dilate(red_mask, kernel, iterations=1)

    inverse_mask = cv2.bitwise_not(red_mask)
    
    cloak_area = cv2.bitwise_and(background, background, mask=red_mask)
    visible_area = cv2.bitwise_and(frame, frame, mask=inverse_mask)

    final_output = cv2.addWeighted(cloak_area, 1, visible_area, 1, 0)

    #display final output
    cv2.imshow("Invisibility Cloak", final_output)

    #end program if esc or q is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

#close all windows
cap.release()
cv2.destroyAllWindows()