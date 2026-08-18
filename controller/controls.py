import serial
import keyboard
import time

# Set up the serial connection (adjust the COM port and baud rate as needed)
# Replace 'COM3' with your Arduino's serial port
arduino = serial.Serial('COM5', 19200)
time.sleep(2)  # Wait for the serial connection to initialize


def send_keypress_to_arduino(key):
    if key == 'a':
        arduino.write(b'a')  # Send 'a' for clockwise
        print("Sent 'a' (Clockwise)")
    elif key == 'd':
        arduino.write(b'd')  # Send 'd' for counterclockwise
        print("Sent 'd' (Counterclockwise)")
    elif key == 'w':
        arduino.write(b'w')  # Send 'w' to turn on (PWM 255)
        print("Sent 'w' (Full On)")


try:
    print("Press 'a' for clockwise, 'd' for counterclockwise, 'w' for full on, or 'q' to quit.")
    while True:
        # Check if a key is pressedq
        if keyboard.is_pressed('a'):
            send_keypress_to_arduino('a')
        elif keyboard.is_pressed('d'):
            send_keypress_to_arduino('d')
        elif keyboard.is_pressed('w'):
            send_keypress_to_arduino('w')
        elif keyboard.is_pressed('q'):  # Press 'q' to exit the loop
            print("Exiting...")
            break

except KeyboardInterrupt:
    print("Program interrupted")

finally:
    arduino.close()
