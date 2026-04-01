const int irSensorPin = 2;
const int led1 = 8;
const int led2 = 9;
const int led3 = 10;

const int objectDetectedState = LOW;

void setup() {
  pinMode(irSensorPin, INPUT);
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  pinMode(led3, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int sensorValue = digitalRead(irSensorPin);
  bool objectDetected = (sensorValue == objectDetectedState);

  digitalWrite(led1, objectDetected);
  digitalWrite(led2, objectDetected);
  digitalWrite(led3, objectDetected);

  if (objectDetected) {
    Serial.println("Object detected");
  } else {
    Serial.println("No object detected");
  }

  delay(200);
}
