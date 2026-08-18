#define SIGNAL_PIN 3       // Define the pin to toggle (pin 3)
#define SIGNAL_PIN_1 10   // Define the pin to toggle (pin 10)

// PWM values
#define PWM_NEUTRAL 28     // Neutral position (middle)
#define PWM_CLOCKWISE 0    // Clockwise (low value)
#define PWM_COUNTERCLOCKWISE 255  // Counterclockwise (high value)

void setup() {
  Serial.begin(19200);           // Start serial communication
  pinMode(SIGNAL_PIN, OUTPUT);   // Set SIGNAL_PIN as an output
  pinMode(SIGNAL_PIN_1, OUTPUT);   // Set SIGNAL_PIN_1 as an output

  // Start with neutral PWM value on both pins (ensure motor stays still on startup)
  analogWrite(SIGNAL_PIN, 28);
  analogWrite(SIGNAL_PIN_1, 0);
}

void loop() {
  // Check for serial commands
  if (Serial.available() > 0) {
    char command = Serial.read();
    
    // Control the motor direction based on input command
    if (command == 'a') {
      // Clockwise for SIGNAL_PIN (set to low)
      analogWrite(SIGNAL_PIN, PWM_CLOCKWISE);
      delay(1); // Wait for 1 millisecond
      analogWrite(SIGNAL_PIN, PWM_NEUTRAL); // Return to neutral after 1ms
    }
    else if (command == 'd') {
      // Counterclockwise for SIGNAL_PIN (set to high)
      analogWrite(SIGNAL_PIN, PWM_COUNTERCLOCKWISE);
      delay(1); // Wait for 1 millisecond
      analogWrite(SIGNAL_PIN, PWM_NEUTRAL); // Return to neutral after 1ms
    }
    if (command == 'w') {
      // Turn on SIGNAL_PIN_1 with PWM 255 (fully on)
      analogWrite(SIGNAL_PIN_1, 200); // PWM 255
      delay(1); // Wait for 1 millisecond
      analogWrite(SIGNAL_PIN_1, 28); // Turn off and return to neutral after 1ms
    }
  }
}