import cv2
image = cv2.imread("download (1).jpg")
cv2.namedwindow("Loaded Image", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Loaded image", 800, 500)
cv2.inshow("Loaded image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f"image Dimension: {image.shape}")
