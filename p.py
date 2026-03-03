import cv2
import mediapipe as mp
import numpy as np
import mss
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# --- Configuración MediaPipe ---
mp_face_mesh = mp.tasks.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    refine_landmarks=True,
    max_num_faces=1
)

# --- Obtener resolución real de pantalla ---
with mss.mss() as sct:
    monitor = sct.monitors[1]
    screen_w = monitor["width"]
    screen_h = monitor["height"]

print("Resolución pantalla:", screen_w, "x", screen_h)

# --- Cámara ---
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:
        mesh = results.multi_face_landmarks[0]

        # Iris derecho
        iris = mesh.landmark[474]

        # Coordenadas normalizadas → cámara
        cam_h, cam_w, _ = frame.shape
        eye_x = iris.x
        eye_y = iris.y

        # Mapear a pantalla
        screen_x = int(eye_x * screen_w)
        screen_y = int(eye_y * screen_h)

        print("Mirando en pantalla:", screen_x, screen_y)

        # Dibujar en cámara (visual)
        cam_px = int(eye_x * cam_w)
        cam_py = int(eye_y * cam_h)
        cv2.circle(frame, (cam_px, cam_py), 5, (0, 255, 0), -1)

    cv2.imshow("Eye Tracking - Quick Mode", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()