const int trigPin = 9;
const int echoPin = 10;

const int redLed = 2;
const int yellowLed = 3;
const int greenLed = 4;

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
  pinMode(redLed, OUTPUT);
  pinMode(yellowLed, OUTPUT);
  pinMode(greenLed, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  float distance = readDistanceCm();

  digitalWrite(redLed, LOW);
  digitalWrite(yellowLed, LOW);
  digitalWrite(greenLed, LOW);

  if (distance < 0) {
    Serial.println("No object detected");
  } else {
    Serial.print("Distance: " );
    Serial.print(distance);
    Serial.println(" cm");

    if (distance <= 10) {
      digitalWrite(redLed, HIGH);
    } else if (distance <= 20) {
      digitalWrite(yellowLed, HIGH);
    } else {
      digitalWrite(greenLed, HIGH);
    }
  }

  delay(300);
}
