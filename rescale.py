import cv2 as cv


# images resizing
img = cv.imread('Photos/image2.jpg')
cv.imshow('poster', img)


def rescaleFrame(frame, scale=0.75):
    # Images, Videos and Live Video
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)

    dimensions = (width,height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)


def changeRes(width, height):
    # Live Video
    capture.set(3, width)
    capture.set(4, height)

# resizing images
resized_image = rescaleFrame(img, scale=0.2)
cv.imshow('Image Resized', resized_image)

capture = cv.VideoCapture('Videos/june.mp4')

while True:
    isTrue, frame = capture.read()
    frame_resized = rescaleFrame(frame, scale=0.5)


    cv.imshow('Video', frame)
    cv.imshow('Video Resized', frame_resized)


    if cv.waitKey(20) & 0xFF==ord('d'):
        break

capture.release()