import cv2
import numpy as np
import mediapipe as mp
import time
import winsound   # 🔊 buzzer sound (Windows)

# ================= CONFIG =================
EAR_THRESHOLD = 0.23      # Eye closed threshold
DROWSY_TIME = 1.5         # Seconds
# =========================================

# MediaPipe FaceMesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Eye landmark indices (MediaPipe)
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]


# ---------- Helper Functions ----------
def euclidean(p1, p2):
    return np.linalg.norm(np.array(p1) - np.array(p2))


def calculate_ear(eye):
    A = euclidean(eye[1], eye[5])
    B = euclidean(eye[2], eye[4])
    C = euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)


def play_alarm():
    # frequency (Hz), duration (ms)
    winsound.Beep(2500, 700)
# -------------------------------------


# Camera start
cap = cv2.VideoCapture(0)

start_drowsy_time = None
start_time = time.time()
frame_count = 0

print("[INFO] Drowsiness Detection Started...")

while True:
    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Camera not accessible")
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    ear = None

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:

            left_eye = []
            right_eye = []

            for idx in LEFT_EYE:
                lm = face_landmarks.landmark[idx]
                left_eye.append((int(lm.x * w), int(lm.y * h)))

            for idx in RIGHT_EYE:
                lm = face_landmarks.landmark[idx]
                right_eye.append((int(lm.x * w), int(lm.y * h)))

            left_ear = calculate_ear(left_eye)
            right_ear = calculate_ear(right_eye)
            ear = (left_ear + right_ear) / 2.0

            # Draw eye landmarks
            for p in left_eye + right_eye:
                cv2.circle(frame, p, 2, (0, 255, 0), -1)

            # -------- Drowsiness Logic --------
            if ear < EAR_THRESHOLD:
                if start_drowsy_time is None:
                    start_drowsy_time = time.time()
                else:
                    if time.time() - start_drowsy_time >= DROWSY_TIME:
                        cv2.putText(
                            frame,
                            "DROWSY ALERT!",
                            (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1.2,
                            (0, 0, 255),
                            3
                        )
                        play_alarm()
            else:
                start_drowsy_time = None
            # ---------------------------------

    # FPS calculation
    frame_count += 1
    fps = frame_count / (time.time() - start_time)

    cv2.putText(
        frame,
        f"EAR: {ear:.2f}" if ear else "EAR: --",
        (30, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 0),
        2
    )

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (30, 70),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 0),
        2
    )

    cv2.imshow("Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()