import cv2
import os

img=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/pumpkincat.jpg', cv2.IMREAD_COLOR)
cv2.imshow('Pumpkin Cat', img)
cv2.waitKey(0)

img2=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/beige.png', cv2.IMREAD_COLOR)
cv2.imshow('BG of Pumpkin Cat', img2)
cv2.waitKey(0)

img_resized=cv2.resize(img, (300,300))
cv2.imshow('Pumpkin Cat Resized', img_resized)
cv2.waitKey(0)

img2_resized=cv2.resize(img2, (300,300))
cv2.imshow('BG of Pumpkin Cat Resized', img2_resized)
cv2.waitKey(0)

subtracted=cv2.subtract(img_resized, img2_resized)
cv2.imshow('Subtracted Image (Pumpkin Cat and BG of Pumpkin Cat)', subtracted)
cv2.waitKey(0)