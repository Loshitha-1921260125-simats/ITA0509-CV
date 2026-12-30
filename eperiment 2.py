import cv2
from tkinter import filedialog

path = filedialog.askopenfilename()

image = cv2.imread(path)

if image is not None:
    blurred_image = cv2.GaussianBlur(image, (15, 15), 0)

    cv2.imshow("Original Image", image)
    cv2.imshow("Blurred Image", blurred_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found")
