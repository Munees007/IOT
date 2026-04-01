const int irSensorPin = 2;
const int ledPin = 8;

// Most obstacle IR modules go LOW when an object is detected.
const int objectDetectedState = LOW;

void setup() {
  pinMode(irSensorPin, INPUT);
  pinMode(ledPin, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int sensorValue = digitalRead(irSensorPin);
  bool objectDetected = (sensorValue == objectDetectedState);

  if (objectDetected) {
    digitalWrite(ledPin, HIGH);
    Serial.println("Object detected");
  } else {
    digitalWrite(ledPin, LOW);
    Serial.println("No object detected");
  }

  delay(200);
}
