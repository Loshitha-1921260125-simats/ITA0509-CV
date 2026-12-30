import cv2
import matplotlib.pyplot as plt
from tkinter import filedialog

path = filedialog.askopenfilename()
image = cv2.imread(path)

if image is not None:
    color_channels = ('b', 'g', 'r')

    plt.figure(figsize=(10, 5))

    for i, color in enumerate(color_channels):
        histogram = cv2.calcHist([image], [i],
                                None, [256], [0, 256])

        plt.plot(histogram, color=color,
                 label=color.upper() + " Channel")

    plt.xlim([0, 256])
    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.legend()

    cv2.imshow("Original Image", image)
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Image not found")
