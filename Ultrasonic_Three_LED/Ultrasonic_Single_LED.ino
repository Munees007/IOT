const int trigPin = 9;
const int echoPin = 10;
const int ledPin = 8;
const float triggerDistance = 15.0;

float readDistanceCm() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH, 30000);
  if (duration == 0) {
    return -1;
  }

  return duration * 0.0343 / 2.0;
}

void setup() {
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(ledPin, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  float distance = readDistanceCm();

  if (distance < 0) {
    digitalWrite(ledPin, LOW);
    Serial.println("No object detected");
  } else {
    Serial.print("Distance: " );
    Serial.print(distance);
    Serial.println(" cm");
    digitalWrite(ledPin, distance <= triggerDistance ? HIGH : LOW);
  }

  delay(300);
}
