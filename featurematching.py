import cv2

print("=== Feature Matching ===")
print("1. Use Webcam")
print("2. Use Files")
choice = input("Choose (1 or 2): ")

if choice == '1':
    # Webcam mode
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Cannot open webcam!")
        exit()
    
    print("Press SPACE to capture Image 1")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Cannot read from webcam")
            exit()
        cv2.putText(frame, 'Press SPACE for Image 1', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow('Capture', frame)
        if cv2.waitKey(1) & 0xFF == ord(' '):
            img1 = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            print("Image 1 captured!")
            break
    
    print("Press SPACE to capture Image 2")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Cannot read from webcam")
            exit()
        cv2.putText(frame, 'Press SPACE for Image 2', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow('Capture', frame)
        if cv2.waitKey(1) & 0xFF == ord(' '):
            img2 = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            print("Image 2 captured!")
            break
    
    cap.release()
    cv2.destroyAllWindows()

elif choice == '2':
    # File mode
    file1 = input("Enter first image filename: ")
    file2 = input("Enter second image filename: ")
    
    img1 = cv2.imread(file1, 0)
    img2 = cv2.imread(file2, 0)
    
    if img1 is None:
        print(f"Error: Cannot read {file1}")
        exit()
    if img2 is None:
        print(f"Error: Cannot read {file2}")
        exit()
    
    print("Images loaded successfully!")

else:
    print("Invalid choice!")
    exit()

# Find features
orb = cv2.ORB_create()
kp1, des1 = orb.detectAndCompute(img1, None)
kp2, des2 = orb.detectAndCompute(img2, None)

# Match features
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = sorted(bf.match(des1, des2), key=lambda x: x.distance)

# Show result
img1_color = cv2.cvtColor(img1, cv2.COLOR_GRAY2BGR)
img2_color = cv2.cvtColor(img2, cv2.COLOR_GRAY2BGR)
result = cv2.drawMatches(img1_color, kp1, img2_color, kp2, matches[:10], None, flags=2)-->

print(f"Matches found: {len(matches)}")
cv2.imshow('Feature Matching - Press any key to close', result)
cv2.waitKey(0)
cv2.destroyAllWindows()
