#include <Servo.h>

const int moisturePin = A0;
const int servoPin = 9;

const int dryThreshold = 500;
const int closedAngle = 0;
const int openAngle = 90;

Servo soilServo;

void setup() {
  soilServo.attach(servoPin);
  soilServo.write(closedAngle);
  Serial.begin(9600);
}

void loop() {
  int moistureValue = analogRead(moisturePin);

  Serial.print("Moisture value: ");
  Serial.println(moistureValue);

  if (moistureValue > dryThreshold) {
    soilServo.write(openAngle);
    Serial.println("Soil is dry -> servo moved to OPEN position");
  } else {
    soilServo.write(closedAngle);
    Serial.println("Soil is wet enough -> servo moved to CLOSED position");
  }

  delay(1000);
}
