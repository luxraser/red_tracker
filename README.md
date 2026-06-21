# Red Tracker

Ein Python-Programm, das rote Objekte auf dem Bildschirm per Webcam erkennt und zwei Servos über Arduino steuert, um ihnen zu folgen. Zusätzlich kann ein Joystick die Maus bewegen.

## Funktionsweise

1. Der Bildschirm wird mit `mss` aufgenommen.
2. OpenCV konvertiert das Bild in den HSV-Farbraum und erkennt rote Bereiche.
3. Der Mittelpunkt des größten roten Objekts wird berechnet.
4. Die Abweichung zur Mausposition wird als Servo-Signal an einen Arduino über `COM4` (115200 Baud) gesendet.
5. Joystick-Eingaben vom Arduino werden als Mausbewegung übersetzt.

## Voraussetzungen

```
pip install opencv-python numpy mss pyserial pyautogui
```

- Arduino muss an **COM4** angeschlossen sein.
- Arduino-Sketch muss Servo-Befehle im Format `x,y\n` empfangen und Joystick-Werte im Format `x,y\n` senden.

## Starten

```bash
python red_tracker/red_tracker.py
```

Mit **ESC** oder **Q** beenden.

## Einstellungen

| Variable    | Bedeutung                                      | Standard |
|-------------|------------------------------------------------|----------|
| `strength`  | Wie stark die Servos auf Abweichung reagieren  | `0.04`   |
| `dead_zone` | Pixel-Toleranz, bevor Servos sich bewegen      | `5`      |
