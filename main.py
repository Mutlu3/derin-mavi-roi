import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Görüntü boyutları
    height, width, _ = frame.shape

    # Merkez
    center_x = width // 2
    center_y = height // 2

    # 200x200 ROI
    x1 = center_x - 100
    x2 = center_x + 100
    y1 = center_y - 100
    y2 = center_y + 100

    # ROI al
    roi = frame[y1:y2, x1:x2]

    # Grayscale yap
    gray_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    gray_roi_bgr = cv2.cvtColor(gray_roi, cv2.COLOR_GRAY2BGR)

    # Geri yerleştir
    frame[y1:y2, x1:x2] = gray_roi_bgr

    # 🔴 KIRMIZI ÇERÇEVE
    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        (0, 0, 255),  # BGR -> kırmızı
        2
    )

    # 🟢 YAZI
    cv2.putText(
        frame,
        "Filtre: gray",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),  # yeşil
        2
    )

    cv2.imshow("Derin Mavi - ROI", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
