# import cv2
# import requests
# import time

# face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# def detect_faces(frame):
#     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#     faces = face_cascade.detectMultiScale(gray, 1.1, 4)
#     return len(faces)

# cap = cv2.VideoCapture(0)

# last_sent_time = time.time()

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     num_faces = detect_faces(frame)
#     cv2.putText(frame, f'People Count: {num_faces}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
#     cv2.imshow('Face Detection', frame)

#     # Send data to Flask backend every 5 seconds
#     if time.time() - last_sent_time >= 5:
#         try:
#             response = requests.post('http://localhost:5000/save_detection', json={'people_count': num_faces})
#             if response.status_code == 200:
#                 print('Data sent successfully')
#         except requests.exceptions.RequestException as e:
#             print(f'Error sending data: {e}')
#         last_sent_time = time.time()

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()
import cv2
import requests

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def detect_faces(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    return len(faces)

cap = cv2.VideoCapture(0)   

while True:
    ret, frame = cap.read()
    if not ret:
        break

    num_faces = detect_faces(frame)
    cv2.putText(frame, f'People Count: {num_faces}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2, cv2.LINE_AA)
    cv2.imshow('Face Detection', frame)


    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
