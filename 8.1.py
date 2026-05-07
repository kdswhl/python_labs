import cv2

img = cv2.imread("C:\\Users\\darad\\Downloads\\variant-3.jpeg")

if img is not None:
    hsv_img = cv2.resize(cv2.cvtColor(img, cv2.COLOR_BGR2HSV), (600, 400))
    cv2.imshow('HSV Image', hsv_img)
    cv2.moveWindow('HSV Image', 400, 300)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else: print("Файл не найден. Проверьте путь")
