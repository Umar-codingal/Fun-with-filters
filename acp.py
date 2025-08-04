import cv2
import numpy as np


r_intensity = 1.0
g_intensity = 1.0
b_intensity = 1.0
filter_type = "none"
frame_to_save = None

def apply_filters(frame):
    global r_intensity, g_intensity, b_intensity, filter_type

    frame = frame.astype(np.float32)
    frame[:, :, 0] *= b_intensity  
    frame[:, :, 1] *= g_intensity 
    frame[:, :, 2] *= r_intensity  
    frame = np.clip(frame, 0, 255).astype(np.uint8)

    if filter_type == "gray":
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    elif filter_type == "sepia":
        kernel = np.array([[0.272, 0.534, 0.131],
                           [0.349, 0.686, 0.168],
                           [0.393, 0.769, 0.189]])
        return cv2.transform(frame, kernel)
    elif filter_type == "invert":
        return cv2.bitwise_not(frame)
    else:
        return frame

cap = cv2.VideoCapture(0)

print("Controls:\n"
      "r/R - Increase/Decrease Red\n"
      "g/G - Increase/Decrease Green\n"
      "b/B - Increase/Decrease Blue\n"
      "1 - Grayscale\n"
      "2 - Sepia\n"
      "3 - Invert\n"
      "4 - No Filter\n"
      "s - Save Image\n"
      "q - Quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    filtered = apply_filters(frame)
    frame_to_save = filtered.copy()

   
    if len(filtered.shape) == 2:
        cv2.imshow("Filtered", cv2.cvtColor(filtered, cv2.COLOR_GRAY2BGR))
    else:
        cv2.imshow("Filtered", filtered)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        r_intensity = min(r_intensity + 0.1, 3.0)
    elif key == ord('R'):
        r_intensity = max(r_intensity - 0.1, 0.0)
    elif key == ord('g'):
        g_intensity = min(g_intensity + 0.1, 3.0)
    elif key == ord('G'):
        g_intensity = max(g_intensity - 0.1, 0.0)
    elif key == ord('b'):
        b_intensity = min(b_intensity + 0.1, 3.0)
    elif key == ord('B'):
        b_intensity = max(b_intensity - 0.1, 0.0)
    elif key == ord('1'):
        filter_type = "gray"
    elif key == ord('2'):
        filter_type = "sepia"
    elif key == ord('3'):
        filter_type = "invert"
    elif key == ord('4'):
        filter_type = "none"
    elif key == ord('s'):
        filename = "saved_filter.png"
        cv2.imwrite(filename, frame_to_save)
        print(f"Image saved as {filename}")
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
