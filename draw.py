import cv2 as cv
import numpy as np

blank = np.zeros((500, 500, 3), dtype='uint8')
# cv.imshow('Blank', blank)


# Paint the image with ceratin color
# blank[200:300, 300:400] = 0, 0, 255
# cv.imshow('Green', blank)

# Draw a rectangle

# cv.rectangle(blank, (0, 0), (250, 250), (0, 255, 0), thickness=cv.FILLED)
cv.rectangle(blank, (0, 0), (blank.shape[1]//2, blank.shape[1]//2), (0, 255, 0), thickness=-1)
cv.imshow('Rectangle', blank)


# Draw a circle
cv.circle(blank, (blank.shape[1]//2, blank.shape[0]//2), 40, (0, 0, 255), thickness=3)
cv.imshow('Circle', blank)

# Draw a line
cv.line(blank, (100, 300), (blank.shape[1]//2, blank.shape[0]//2), (255, 0, 0), thickness=3)
cv.imshow('line', blank)


# Write text on image
cv.putText(blank, "Hello, i'm Iswaran", (0, 225), cv.FONT_HERSHEY_TRIPLEX, 1.0, (0, 0, 255), thickness=2)
cv.imshow('Text', blank)

cv.waitKey(0)