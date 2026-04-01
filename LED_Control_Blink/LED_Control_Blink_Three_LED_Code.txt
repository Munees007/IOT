const int led1 = 8;
const int led2 = 9;
const int led3 = 10;
const int buttonPin = 2;

bool blinkingEnabled = false;
bool ledState = false;
int lastButtonReading = HIGH;
int stableButtonState = HIGH;

unsigned long lastDebounceTime = 0;
unsigned long lastBlinkTime = 0;

const unsigned long debounceDelay = 50;
const unsigned long blinkInterval = 500;

void setAllLeds(bool state) {
  digitalWrite(led1, state);
  digitalWrite(led2, state);
  digitalWrite(led3, state);
}

void setup() {
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  pinMode(led3, OUTPUT);
  pinMode(buttonPin, INPUT_PULLUP);
}

void loop() {
  int reading = digitalRead(buttonPin);

  if (reading != lastButtonReading) {
    lastDebounceTime = millis();
  }

  if ((millis() - lastDebounceTime) > debounceDelay) {
    if (reading != stableButtonState) {
      stableButtonState = reading;
      if (stableButtonState == LOW) {
        blinkingEnabled = !blinkingEnabled;
      }
    }
  }

  lastButtonReading = reading;

  if (blinkingEnabled) {
    if (millis() - lastBlinkTime >= blinkInterval) {
      lastBlinkTime = millis();
      ledState = !ledState;
      setAllLeds(ledState);
    }
  } else {
    ledState = false;
    setAllLeds(false);
  }
}
