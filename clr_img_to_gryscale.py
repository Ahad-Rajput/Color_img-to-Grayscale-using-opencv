import cv2

# print(cv2.__version__)

img_path = input("Enter full path of the image: ")
choice = int(input("Press (1) to just view the output\nPress (2) to save the output\nEnter your choice: "))

img = cv2.imread(img_path)

if img is not None:
    gry_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    if choice == 1:
        cv2.imshow("GrayScale Img", gry_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    elif choice == 2:
        cv2.imwrite("GrayScale_img.jpg", gry_img)
        cv2.imshow("GrayScale Img", gry_img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Invalid choice!!")
else:
    print("Image not found!")
        