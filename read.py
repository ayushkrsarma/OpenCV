import cv2 as cv

img = cv.imread('Photos/image2.jpg')

# reading images

# cv.imshow('poster', img)
# cv.waitKey(0)


# reading videos

capture = cv.VideoCapture('Videos/june.mp4')

while True:
    isTrue, frame = capture.read()
    cv.imshow('Video', frame)


    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()
cv.destroyAllWindows()
