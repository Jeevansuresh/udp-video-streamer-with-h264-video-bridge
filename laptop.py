#!/usr/bin/env python3
import cv2
import sys

PORT = sys.argv[1]

cap = cv2.VideoCapture(
    f"udp://0.0.0.0:{PORT}?overrun_nonfatal=1&buffer_size=200000",
    cv2.CAP_FFMPEG
)

while True:
    ret, frame = cap.read()
    if ret and frame is not None:
        cv2.imshow(f"Camera {PORT}", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


'''
python3 recv_cam.py 5000
python3 recv_cam.py 5001
'''