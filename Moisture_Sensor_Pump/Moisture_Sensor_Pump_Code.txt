const int moisturePin = A0;
const int relayPin = 7;

const int dryThreshold = 500;

// Common relay modules are active LOW.
const int relayOn = LOW;
const int relayOff = HIGH;

void setup() {
  pinMode(relayPin, OUTPUT);
  digitalWrite(relayPin, relayOff);
  Serial.begin(9600);
}

void loop() {
  int moistureValue = analogRead(moisturePin);

  Serial.print("Moisture value: ");
  Serial.println(moistureValue);

  if (moistureValue > dryThreshold) {
    digitalWrite(relayPin, relayOn);
    Serial.println("Soil is dry -> pump ON");
  } else {
    digitalWrite(relayPin, relayOff);
    Serial.println("Soil is wet enough -> pump OFF");
  }

  delay(1000);
}
