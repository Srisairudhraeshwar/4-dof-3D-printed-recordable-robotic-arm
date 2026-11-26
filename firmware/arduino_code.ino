```cpp
#include <Servo.h>

// Define the 4 Servo objects
Servo servoBase;
Servo servoShoulder;
Servo servoElbow;
Servo servoGripper;

// Direct-drive PWM pins on Arduino Uno
const int PIN_BASE     = 3;
const int PIN_SHOULDER = 5;
const int PIN_ELBOW    = 6;
const int PIN_GRIPPER  = 9;

// Default home angles
int angleBase     = 90;
int angleShoulder = 90;
int angleElbow    = 90;
int angleGripper  = 45;

String inputString = "";
bool stringComplete = false;

void setup() {
  Serial.begin(9600);
  inputString.reserve(64);

  // Attach servos to native PWM pins
  servoBase.attach(PIN_BASE);
  servoShoulder.attach(PIN_SHOULDER);
  servoElbow.attach(PIN_ELBOW);
  servoGripper.attach(PIN_GRIPPER);

  // Move arm to initial home position
  moveServos(angleBase, angleShoulder, angleElbow, angleGripper);
}

void loop() {
  if (stringComplete) {
    parseAndExecute(inputString);
    inputString = "";
    stringComplete = false;
  }
}

// Read incoming serial data packets ("A1,A2,A3,A4\n")
void serialEvent() {
  while (Serial.available()) {
    char inChar = (char)Serial.read();
    if (inChar == '\n') {
      stringComplete = true;
    } else {
      inputString += inChar;
    }
  }
}

// Parse comma-separated angles and apply safety constraints
void parseAndExecute(String data) {
  int firstComma  = data.indexOf(',');
  int secondComma = data.indexOf(',', firstComma + 1);
  int thirdComma  = data.indexOf(',', secondComma + 1);

  if (firstComma > 0 && secondComma > firstComma && thirdComma > secondComma) {
    int a1 = data.substring(0, firstComma).toInt();
    int a2 = data.substring(firstComma + 1, secondComma).toInt();
    int a3 = data.substring(secondComma + 1, thirdComma).toInt();
    int a4 = data.substring(thirdComma + 1).toInt();

    // Constrain angles to safe mechanical limits (0 to 180 degrees)
    angleBase     = constrain(a1, 0, 180);
    angleShoulder = constrain(a2, 0, 180);
    angleElbow    = constrain(a3, 0, 180);
    angleGripper  = constrain(a4, 0, 180);

    moveServos(angleBase, angleShoulder, angleElbow, angleGripper);
  }
}

void moveServos(int b, int s, int e, int g) {
  servoBase.write(b);
  servoShoulder.write(s);
  servoElbow.write(e);
  servoGripper.write(g);
}
