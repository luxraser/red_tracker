import cv2
import numpy as np
import mss
import serial
import time
import pyautogui


# Arduino COM4

arduino = serial.Serial(
    "COM4",
    115200
)

time.sleep(2)

print("Arduino verbunden")



pyautogui.PAUSE = 0



# Bildschirm

sct = mss.MSS()

monitor = sct.monitors[1]



screen_w = monitor["width"]
screen_h = monitor["height"]



# Fenster

cv2.namedWindow(
    "Red Tracker",
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    "Red Tracker",
    800,
    450
)



# Einstellungen

strength = 0.04

dead_zone = 5



# Maus Bildschirmgröße

mouse_screen = pyautogui.size()



while True:



    # Bildschirm aufnehmen

    img = np.array(
        sct.grab(monitor)
    )


    frame = cv2.cvtColor(
        img,
        cv2.COLOR_BGRA2BGR
    )



    hsv = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2HSV
    )



    # Rot erkennen

    lower1 = np.array(
        [0,120,70]
    )

    upper1 = np.array(
        [10,255,255]
    )


    lower2 = np.array(
        [170,120,70]
    )

    upper2 = np.array(
        [180,255,255]
    )


    mask = (
        cv2.inRange(
            hsv,
            lower1,
            upper1
        )
        +
        cv2.inRange(
            hsv,
            lower2,
            upper2
        )
    )



    contours,_ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )



    if contours:


        biggest = max(
            contours,
            key=cv2.contourArea
        )


        if cv2.contourArea(biggest) > 50:


            M = cv2.moments(biggest)



            if M["m00"] != 0:



                red_x = int(
                    M["m10"] / M["m00"]
                )

                red_y = int(
                    M["m01"] / M["m00"]
                )



                cv2.circle(
                    frame,
                    (red_x, red_y),
                    15,
                    (0,255,0),
                    -1
                )



                # echte Mausposition

                mouse = pyautogui.position()



                mouse_x = int(
                    mouse.x * screen_w / mouse_screen.width
                )


                mouse_y = int(
                    mouse.y * screen_h / mouse_screen.height
                )



                # Abstand

                error_x = red_x - mouse_x
                error_y = red_y - mouse_y



                # Ziel getroffen

                if (
                    abs(error_x) < dead_zone
                    and
                    abs(error_y) < dead_zone
                ):


                    servo_x = 90
                    servo_y = 90



                else:


                    servo_x = int(
                        90 + error_x * strength
                    )


                    servo_y = int(
                        90 + error_y * strength
                    )



                # Grenzen

                servo_x = max(
                    55,
                    min(125, servo_x)
                )


                servo_y = max(
                    55,
                    min(125, servo_y)
                )



                # Servo senden

                arduino.write(
                    f"{servo_x},{servo_y}\n".encode()
                )



                cv2.putText(
                    frame,
                    f"Rot: {red_x},{red_y}",
                    (30,40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,255),
                    2
                )


                cv2.putText(
                    frame,
                    f"Maus: {mouse_x},{mouse_y}",
                    (30,80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,255),
                    2
                )


                cv2.putText(
                    frame,
                    f"Servo: {servo_x},{servo_y}",
                    (30,120),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255,255,255),
                    2
                )



                print(
                    "Rot:",
                    red_x,
                    red_y,
                    "Maus:",
                    mouse_x,
                    mouse_y,
                    "Servo:",
                    servo_x,
                    servo_y
                )




    # Joystick lesen

    while arduino.in_waiting:


        try:


            data = arduino.readline().decode().strip()


            x,y = data.split(",")


            x = int(x)
            y = int(y)



            move_x = (x-512)*0.08
            move_y = (y-512)*0.08



            if abs(move_x) > 5 or abs(move_y) > 5:


                pyautogui.moveRel(
                    int(move_x),
                    int(move_y)
                )


        except:
            pass




    cv2.imshow(
        "Red Tracker",
        frame
    )



    key = cv2.waitKey(1) & 0xFF


    if key == 27 or key == ord("q"):
        break



arduino.close()

cv2.destroyAllWindows()