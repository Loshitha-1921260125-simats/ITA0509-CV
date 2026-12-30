import cv2
from tkinter import filedialog

path = filedialog.askopenfilename()
image = cv2.imread(path)

if image is not None:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    equalized_image = cv2.equalizeHist(gray_image)

    cv2.imshow("Original Grayscale Image", gray_image)
    cv2.imshow("Histogram Equalized Image", equalized_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found")
