import cv2.imshow()
import serial
import threading
import pyttsx3

engine = pyttsx3.init()
arduino = serial.Serial('COM3', 9600) 
def camera_thread():
    cap = cv2.VideoCapture(0)
    fall_detected = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        if cv2.countNonZero(gray) < 10000:
            if not fall_detected:
                fall_detected = True
                print("⚠️ Fall detected!")
                cv2.putText(frame, "⚠️ Fall Detected!", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
                engine.say("Please help! Fall detected.")
                engine.runAndWait()
        else:
            fall_detected = False

        cv2.imshow("MedSentry", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
def sensor_thread():
    while True:
        try:
            data = arduino.readline().decode('utf-8').strip()
            if data:
                print("Sensor Reading:", data)
                if int(data) > 100:
                    print("⚠️ Abnormal heart rate detected!")
                    engine.say("Warning! Abnormal heart rate detected.")
                    engine.runAndWait()
        except Exception as e:
            print("Sensor Error:", e)
camera = threading.Thread(target=camera_thread)
sensor = threading.Thread(target=sensor_thread)

camera.start()
sensor.start()