from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r'f:\Intresting Projects\IOT')


def load_font(size: int, bold: bool = False):
    candidates = []
    if bold:
        candidates.extend([
            r'C:\Windows\Fonts\arialbd.ttf',
            r'C:\Windows\Fonts\seguisb.ttf',
            r'C:\Windows\Fonts\calibrib.ttf',
        ])
    else:
        candidates.extend([
            r'C:\Windows\Fonts\arial.ttf',
            r'C:\Windows\Fonts\segoeui.ttf',
            r'C:\Windows\Fonts\calibri.ttf',
        ])
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def rounded_box(draw, xy, radius, fill, outline, width=3):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def draw_arrow(draw, start, end, color, width=6):
    draw.line([start, end], fill=color, width=width)
    arrow_size = 12
    x2, y2 = end
    draw.polygon([
        (x2, y2),
        (x2 - arrow_size, y2 - arrow_size // 2),
        (x2 - arrow_size, y2 + arrow_size // 2),
    ], fill=color)


def make_image(folder: str, filename_base: str, title: str, right_title: str, rows):
    row_count = len(rows)
    width = 1600
    height = max(900, 260 + row_count * 78)
    image = Image.new('RGB', (width, height), '#f8fafc')
    draw = ImageDraw.Draw(image)

    title_font = load_font(40, bold=True)
    subtitle_font = load_font(24, bold=True)
    text_font = load_font(24)
    small_font = load_font(18)

    draw.rectangle((0, 0, width, 120), fill='#dbeafe')
    draw.text((70, 32), title, font=title_font, fill='#0f172a')
    draw.text((70, 78), 'Generated project circuit image', font=small_font, fill='#334155')

    left_box = (70, 170, 520, height - 80)
    right_box = (1080, 170, 1530, height - 80)
    rounded_box(draw, left_box, 28, '#ffffff', '#94a3b8')
    rounded_box(draw, right_box, 28, '#ffffff', '#94a3b8')

    draw.text((left_box[0] + 30, left_box[1] + 24), 'Arduino Uno', font=subtitle_font, fill='#0f172a')
    draw.text((right_box[0] + 30, right_box[1] + 24), right_title, font=subtitle_font, fill='#0f172a')

    start_y = 260
    line_gap = 78
    left_text_x = 120
    right_text_x = 1120
    arrow_start_x = 410
    arrow_end_x = 1070

    for idx, (left_label, right_label, color) in enumerate(rows):
        y = start_y + idx * line_gap
        rounded_box(draw, (left_box[0] + 28, y - 18, left_box[0] + 180, y + 26), 14, '#e2e8f0', '#cbd5e1', 2)
        draw.text((left_text_x, y - 8), left_label, font=text_font, fill='#0f172a')
        draw_arrow(draw, (arrow_start_x, y + 4), (arrow_end_x, y + 4), color)
        rounded_box(draw, (right_box[0] + 24, y - 18, right_box[2] - 24, y + 26), 14, '#f8fafc', '#cbd5e1', 2)
        draw.text((right_text_x, y - 8), right_label, font=text_font, fill='#0f172a')

    draw.text((70, height - 48), 'Pin mapping image for Arduino IDE project files', font=small_font, fill='#475569')
    out_path = ROOT / folder / f'{filename_base}_Circuit_Diagram.png'
    image.save(out_path)


VARIANTS = {
    'Blinking_LED': [
        {
            'name': 'Blinking_LED_Single_LED',
            'title': 'Blinking LED Single LED Variant',
            'right_title': 'Single LED',
            'code': """const int ledPin = 8;\n\nvoid setup() {\n  pinMode(ledPin, OUTPUT);\n}\n\nvoid loop() {\n  digitalWrite(ledPin, HIGH);\n  delay(1000);\n\n  digitalWrite(ledPin, LOW);\n  delay(1000);\n}\n""",
            'diagram': """Arduino Uno                     Single LED\n-----------                     ----------------------------------------\nD8  ------------------------->  220 ohm resistor -> LED anode (+)\nGND ------------------------->  LED cathode (-)\n""",
            'rows': [
                ('D8', '220 ohm resistor -> LED anode (+)', '#dc2626'),
                ('GND', 'LED cathode (-)', '#475569'),
            ],
        },
        {
            'name': 'Blinking_LED_Three_LED',
            'title': 'Blinking LED Three LED Variant',
            'right_title': 'Three LEDs',
            'code': """const int led1 = 8;\nconst int led2 = 9;\nconst int led3 = 10;\nconst int stepDelay = 500;\n\nvoid setup() {\n  pinMode(led1, OUTPUT);\n  pinMode(led2, OUTPUT);\n  pinMode(led3, OUTPUT);\n}\n\nvoid loop() {\n  digitalWrite(led1, HIGH);\n  digitalWrite(led2, LOW);\n  digitalWrite(led3, LOW);\n  delay(stepDelay);\n\n  digitalWrite(led1, LOW);\n  digitalWrite(led2, HIGH);\n  digitalWrite(led3, LOW);\n  delay(stepDelay);\n\n  digitalWrite(led1, LOW);\n  digitalWrite(led2, LOW);\n  digitalWrite(led3, HIGH);\n  delay(stepDelay);\n}\n""",
            'diagram': """Arduino Uno                     Three LEDs\n-----------                     ----------------------------------------\nD8  ------------------------->  220 ohm resistor -> LED 1 anode (+)\nD9  ------------------------->  220 ohm resistor -> LED 2 anode (+)\nD10 ------------------------->  220 ohm resistor -> LED 3 anode (+)\nGND ------------------------->  All LED cathodes (-)\n""",
            'rows': [
                ('D8', '220 ohm resistor -> LED 1 anode (+)', '#dc2626'),
                ('D9', '220 ohm resistor -> LED 2 anode (+)', '#ca8a04'),
                ('D10', '220 ohm resistor -> LED 3 anode (+)', '#16a34a'),
                ('GND', 'All LED cathodes (-)', '#475569'),
            ],
        },
    ],
    'IR_Sensor': [
        {
            'name': 'IR_Sensor_Single_LED',
            'title': 'IR Sensor Single LED Variant',
            'right_title': 'IR Sensor / Single LED',
            'code': """const int irSensorPin = 2;\nconst int ledPin = 8;\n\nconst int objectDetectedState = LOW;\n\nvoid setup() {\n  pinMode(irSensorPin, INPUT);\n  pinMode(ledPin, OUTPUT);\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  int sensorValue = digitalRead(irSensorPin);\n  bool objectDetected = (sensorValue == objectDetectedState);\n\n  if (objectDetected) {\n    digitalWrite(ledPin, HIGH);\n    Serial.println(\"Object detected\");\n  } else {\n    digitalWrite(ledPin, LOW);\n    Serial.println(\"No object detected\");\n  }\n\n  delay(200);\n}\n""",
            'diagram': """Arduino Uno                     IR Sensor / Single LED\n-----------                     ----------------------------------------\n5V  ------------------------->  IR sensor VCC\nGND ------------------------->  IR sensor GND\nD2  ------------------------->  IR sensor OUT\nD8  ------------------------->  220 ohm resistor -> LED anode (+)\nGND ------------------------->  LED cathode (-)\n""",
            'rows': [
                ('5V', 'IR sensor VCC', '#f59e0b'),
                ('GND', 'IR sensor GND', '#16a34a'),
                ('D2', 'IR sensor OUT', '#1d4ed8'),
                ('D8', '220 ohm resistor -> LED anode (+)', '#dc2626'),
                ('GND', 'LED cathode (-)', '#475569'),
            ],
        },
        {
            'name': 'IR_Sensor_Three_LED',
            'title': 'IR Sensor Three LED Variant',
            'right_title': 'IR Sensor / Three LEDs',
            'code': """const int irSensorPin = 2;\nconst int led1 = 8;\nconst int led2 = 9;\nconst int led3 = 10;\n\nconst int objectDetectedState = LOW;\n\nvoid setup() {\n  pinMode(irSensorPin, INPUT);\n  pinMode(led1, OUTPUT);\n  pinMode(led2, OUTPUT);\n  pinMode(led3, OUTPUT);\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  int sensorValue = digitalRead(irSensorPin);\n  bool objectDetected = (sensorValue == objectDetectedState);\n\n  digitalWrite(led1, objectDetected);\n  digitalWrite(led2, objectDetected);\n  digitalWrite(led3, objectDetected);\n\n  if (objectDetected) {\n    Serial.println(\"Object detected\");\n  } else {\n    Serial.println(\"No object detected\");\n  }\n\n  delay(200);\n}\n""",
            'diagram': """Arduino Uno                     IR Sensor / Three LEDs\n-----------                     ----------------------------------------\n5V  ------------------------->  IR sensor VCC\nGND ------------------------->  IR sensor GND\nD2  ------------------------->  IR sensor OUT\nD8  ------------------------->  220 ohm resistor -> LED 1 anode (+)\nD9  ------------------------->  220 ohm resistor -> LED 2 anode (+)\nD10 ------------------------->  220 ohm resistor -> LED 3 anode (+)\nGND ------------------------->  All LED cathodes (-)\n""",
            'rows': [
                ('5V', 'IR sensor VCC', '#f59e0b'),
                ('GND', 'IR sensor GND', '#16a34a'),
                ('D2', 'IR sensor OUT', '#1d4ed8'),
                ('D8', '220 ohm resistor -> LED 1 anode (+)', '#dc2626'),
                ('D9', '220 ohm resistor -> LED 2 anode (+)', '#ca8a04'),
                ('D10', '220 ohm resistor -> LED 3 anode (+)', '#16a34a'),
                ('GND', 'All LED cathodes (-)', '#475569'),
            ],
        },
    ],
    'LED_Control_Blink': [
        {
            'name': 'LED_Control_Blink_Single_LED',
            'title': 'LED Control with Blink Single LED Variant',
            'right_title': 'Single LED / Push Button',
            'code': """const int ledPin = 8;\nconst int buttonPin = 2;\n\nbool blinkingEnabled = false;\nint lastButtonReading = HIGH;\nint stableButtonState = HIGH;\n\nunsigned long lastDebounceTime = 0;\nunsigned long lastBlinkTime = 0;\n\nconst unsigned long debounceDelay = 50;\nconst unsigned long blinkInterval = 500;\n\nvoid setup() {\n  pinMode(ledPin, OUTPUT);\n  pinMode(buttonPin, INPUT_PULLUP);\n}\n\nvoid loop() {\n  int reading = digitalRead(buttonPin);\n\n  if (reading != lastButtonReading) {\n    lastDebounceTime = millis();\n  }\n\n  if ((millis() - lastDebounceTime) > debounceDelay) {\n    if (reading != stableButtonState) {\n      stableButtonState = reading;\n      if (stableButtonState == LOW) {\n        blinkingEnabled = !blinkingEnabled;\n      }\n    }\n  }\n\n  lastButtonReading = reading;\n\n  if (blinkingEnabled) {\n    if (millis() - lastBlinkTime >= blinkInterval) {\n      lastBlinkTime = millis();\n      digitalWrite(ledPin, !digitalRead(ledPin));\n    }\n  } else {\n    digitalWrite(ledPin, LOW);\n  }\n}\n""",
            'diagram': """Arduino Uno                     Single LED / Push Button\n-----------                     ----------------------------------------\nD8  ------------------------->  220 ohm resistor -> LED anode (+)\nGND ------------------------->  LED cathode (-)\nD2  ------------------------->  Push button one side\nGND ------------------------->  Push button other side\n""",
            'rows': [
                ('D8', '220 ohm resistor -> LED anode (+)', '#dc2626'),
                ('GND', 'LED cathode (-)', '#475569'),
                ('D2', 'Push button one side', '#1d4ed8'),
                ('GND', 'Push button other side', '#16a34a'),
            ],
        },
        {
            'name': 'LED_Control_Blink_Three_LED',
            'title': 'LED Control with Blink Three LED Variant',
            'right_title': 'Three LEDs / Push Button',
            'code': """const int led1 = 8;\nconst int led2 = 9;\nconst int led3 = 10;\nconst int buttonPin = 2;\n\nbool blinkingEnabled = false;\nbool ledState = false;\nint lastButtonReading = HIGH;\nint stableButtonState = HIGH;\n\nunsigned long lastDebounceTime = 0;\nunsigned long lastBlinkTime = 0;\n\nconst unsigned long debounceDelay = 50;\nconst unsigned long blinkInterval = 500;\n\nvoid setAllLeds(bool state) {\n  digitalWrite(led1, state);\n  digitalWrite(led2, state);\n  digitalWrite(led3, state);\n}\n\nvoid setup() {\n  pinMode(led1, OUTPUT);\n  pinMode(led2, OUTPUT);\n  pinMode(led3, OUTPUT);\n  pinMode(buttonPin, INPUT_PULLUP);\n}\n\nvoid loop() {\n  int reading = digitalRead(buttonPin);\n\n  if (reading != lastButtonReading) {\n    lastDebounceTime = millis();\n  }\n\n  if ((millis() - lastDebounceTime) > debounceDelay) {\n    if (reading != stableButtonState) {\n      stableButtonState = reading;\n      if (stableButtonState == LOW) {\n        blinkingEnabled = !blinkingEnabled;\n      }\n    }\n  }\n\n  lastButtonReading = reading;\n\n  if (blinkingEnabled) {\n    if (millis() - lastBlinkTime >= blinkInterval) {\n      lastBlinkTime = millis();\n      ledState = !ledState;\n      setAllLeds(ledState);\n    }\n  } else {\n    ledState = false;\n    setAllLeds(false);\n  }\n}\n""",
            'diagram': """Arduino Uno                     Three LEDs / Push Button\n-----------                     ----------------------------------------\nD8  ------------------------->  220 ohm resistor -> LED 1 anode (+)\nD9  ------------------------->  220 ohm resistor -> LED 2 anode (+)\nD10 ------------------------->  220 ohm resistor -> LED 3 anode (+)\nGND ------------------------->  All LED cathodes (-)\nD2  ------------------------->  Push button one side\nGND ------------------------->  Push button other side\n""",
            'rows': [
                ('D8', '220 ohm resistor -> LED 1 anode (+)', '#dc2626'),
                ('D9', '220 ohm resistor -> LED 2 anode (+)', '#ca8a04'),
                ('D10', '220 ohm resistor -> LED 3 anode (+)', '#16a34a'),
                ('GND', 'All LED cathodes (-)', '#475569'),
                ('D2', 'Push button one side', '#1d4ed8'),
                ('GND', 'Push button other side', '#16a34a'),
            ],
        },
    ],
    'Ultrasonic_Three_LED': [
        {
            'name': 'Ultrasonic_Single_LED',
            'title': 'Ultrasonic Sensor Single LED Variant',
            'right_title': 'HC-SR04 / Single LED',
            'code': """const int trigPin = 9;\nconst int echoPin = 10;\nconst int ledPin = 8;\nconst float triggerDistance = 15.0;\n\nfloat readDistanceCm() {\n  digitalWrite(trigPin, LOW);\n  delayMicroseconds(2);\n  digitalWrite(trigPin, HIGH);\n  delayMicroseconds(10);\n  digitalWrite(trigPin, LOW);\n\n  long duration = pulseIn(echoPin, HIGH, 30000);\n  if (duration == 0) {\n    return -1;\n  }\n\n  return duration * 0.0343 / 2.0;\n}\n\nvoid setup() {\n  pinMode(trigPin, OUTPUT);\n  pinMode(echoPin, INPUT);\n  pinMode(ledPin, OUTPUT);\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  float distance = readDistanceCm();\n\n  if (distance < 0) {\n    digitalWrite(ledPin, LOW);\n    Serial.println(\"No object detected\");\n  } else {\n    Serial.print(\"Distance: \" );\n    Serial.print(distance);\n    Serial.println(\" cm\");\n    digitalWrite(ledPin, distance <= triggerDistance ? HIGH : LOW);\n  }\n\n  delay(300);\n}\n""",
            'diagram': """Arduino Uno                     HC-SR04 / Single LED\n-----------                     ----------------------------------------\n5V  ------------------------->  HC-SR04 VCC\nGND ------------------------->  HC-SR04 GND\nD9  ------------------------->  HC-SR04 TRIG\nD10 ------------------------->  HC-SR04 ECHO\nD8  ------------------------->  220 ohm resistor -> LED anode (+)\nGND ------------------------->  LED cathode (-)\n""",
            'rows': [
                ('5V', 'HC-SR04 VCC', '#f59e0b'),
                ('GND', 'HC-SR04 GND', '#16a34a'),
                ('D9', 'HC-SR04 TRIG', '#1d4ed8'),
                ('D10', 'HC-SR04 ECHO', '#9333ea'),
                ('D8', '220 ohm resistor -> LED anode (+)', '#dc2626'),
                ('GND', 'LED cathode (-)', '#475569'),
            ],
        },
        {
            'name': 'Ultrasonic_Three_LED',
            'title': 'Ultrasonic Sensor Three LED Variant',
            'right_title': 'HC-SR04 / Three LEDs',
            'code': """const int trigPin = 9;\nconst int echoPin = 10;\n\nconst int redLed = 2;\nconst int yellowLed = 3;\nconst int greenLed = 4;\n\nfloat readDistanceCm() {\n  digitalWrite(trigPin, LOW);\n  delayMicroseconds(2);\n  digitalWrite(trigPin, HIGH);\n  delayMicroseconds(10);\n  digitalWrite(trigPin, LOW);\n\n  long duration = pulseIn(echoPin, HIGH, 30000);\n  if (duration == 0) {\n    return -1;\n  }\n\n  return duration * 0.0343 / 2.0;\n}\n\nvoid setup() {\n  pinMode(trigPin, OUTPUT);\n  pinMode(echoPin, INPUT);\n  pinMode(redLed, OUTPUT);\n  pinMode(yellowLed, OUTPUT);\n  pinMode(greenLed, OUTPUT);\n  Serial.begin(9600);\n}\n\nvoid loop() {\n  float distance = readDistanceCm();\n\n  digitalWrite(redLed, LOW);\n  digitalWrite(yellowLed, LOW);\n  digitalWrite(greenLed, LOW);\n\n  if (distance < 0) {\n    Serial.println(\"No object detected\");\n  } else {\n    Serial.print(\"Distance: \" );\n    Serial.print(distance);\n    Serial.println(\" cm\");\n\n    if (distance <= 10) {\n      digitalWrite(redLed, HIGH);\n    } else if (distance <= 20) {\n      digitalWrite(yellowLed, HIGH);\n    } else {\n      digitalWrite(greenLed, HIGH);\n    }\n  }\n\n  delay(300);\n}\n""",
            'diagram': """Arduino Uno                     HC-SR04 / Three LEDs\n-----------                     ----------------------------------------\n5V  ------------------------->  HC-SR04 VCC\nGND ------------------------->  HC-SR04 GND\nD9  ------------------------->  HC-SR04 TRIG\nD10 ------------------------->  HC-SR04 ECHO\nD2  ------------------------->  220 ohm resistor -> Red LED anode (+)\nD3  ------------------------->  220 ohm resistor -> Yellow LED anode (+)\nD4  ------------------------->  220 ohm resistor -> Green LED anode (+)\nGND ------------------------->  All LED cathodes (-)\n""",
            'rows': [
                ('5V', 'HC-SR04 VCC', '#f59e0b'),
                ('GND', 'HC-SR04 GND', '#16a34a'),
                ('D9', 'HC-SR04 TRIG', '#1d4ed8'),
                ('D10', 'HC-SR04 ECHO', '#9333ea'),
                ('D2', '220 ohm resistor -> Red LED anode (+)', '#dc2626'),
                ('D3', '220 ohm resistor -> Yellow LED anode (+)', '#ca8a04'),
                ('D4', '220 ohm resistor -> Green LED anode (+)', '#16a34a'),
                ('GND', 'All LED cathodes (-)', '#475569'),
            ],
        },
    ],
}


for folder, variants in VARIANTS.items():
    folder_path = ROOT / folder
    for variant in variants:
        base = variant['name']
        (folder_path / f'{base}.ino').write_text(variant['code'], encoding='ascii')
        (folder_path / f'{base}_Code.txt').write_text(variant['code'], encoding='ascii')
        (folder_path / f'{base}_Circuit_Diagram.txt').write_text(variant['diagram'], encoding='ascii')
        make_image(folder, base, variant['title'], variant['right_title'], variant['rows'])

(ROOT / 'Blinking_LED.md').write_text("""# Blinking LED\n\nThis exercise now has two variants.\n\n## Single LED Variant\n- Sketch: `Blinking_LED/Blinking_LED_Single_LED.ino`\n- Code file: `Blinking_LED/Blinking_LED_Single_LED_Code.txt`\n- Circuit image: `Blinking_LED/Blinking_LED_Single_LED_Circuit_Diagram.png`\n- Circuit text: `Blinking_LED/Blinking_LED_Single_LED_Circuit_Diagram.txt`\n- Wiring: pin 8 -> resistor -> LED, LED negative -> GND\n- Working: one LED blinks ON and OFF every 1 second\n\n## Three LED Variant\n- Sketch: `Blinking_LED/Blinking_LED_Three_LED.ino`\n- Code file: `Blinking_LED/Blinking_LED_Three_LED_Code.txt`\n- Circuit image: `Blinking_LED/Blinking_LED_Three_LED_Circuit_Diagram.png`\n- Circuit text: `Blinking_LED/Blinking_LED_Three_LED_Circuit_Diagram.txt`\n- Wiring: pins 8, 9, 10 -> separate resistors -> LED 1, LED 2, LED 3\n- Wiring: all LED negative legs -> GND\n- Working: LEDs glow one after another with 500 ms delay\n\n## Default File\n- `Blinking_LED/Blinking_LED.ino` currently matches the three LED sequential version\n""", encoding='ascii')

(ROOT / 'IR_Sensor.md').write_text("""# IR Sensor\n\nThis exercise now has two LED output variants.\n\n## Single LED Variant\n- Sketch: `IR_Sensor/IR_Sensor_Single_LED.ino`\n- Code file: `IR_Sensor/IR_Sensor_Single_LED_Code.txt`\n- Circuit image: `IR_Sensor/IR_Sensor_Single_LED_Circuit_Diagram.png`\n- Circuit text: `IR_Sensor/IR_Sensor_Single_LED_Circuit_Diagram.txt`\n- Wiring: IR OUT -> pin 2, LED -> pin 8 through resistor, LED negative -> GND\n- Working: object detected turns one LED ON\n\n## Three LED Variant\n- Sketch: `IR_Sensor/IR_Sensor_Three_LED.ino`\n- Code file: `IR_Sensor/IR_Sensor_Three_LED_Code.txt`\n- Circuit image: `IR_Sensor/IR_Sensor_Three_LED_Circuit_Diagram.png`\n- Circuit text: `IR_Sensor/IR_Sensor_Three_LED_Circuit_Diagram.txt`\n- Wiring: IR OUT -> pin 2, LEDs -> pins 8, 9, 10 through separate resistors\n- Wiring: all LED negative legs -> GND\n- Working: object detected turns all three LEDs ON\n\n## Note\n- Many IR modules are active LOW. Change `objectDetectedState` to `HIGH` if your module works opposite.\n- `IR_Sensor/IR_Sensor.ino` remains the original single LED version.\n""", encoding='ascii')

(ROOT / 'LED_Control_Blink.md').write_text("""# LED Control with Blink\n\nThis exercise now has two button-controlled variants.\n\n## Single LED Variant\n- Sketch: `LED_Control_Blink/LED_Control_Blink_Single_LED.ino`\n- Code file: `LED_Control_Blink/LED_Control_Blink_Single_LED_Code.txt`\n- Circuit image: `LED_Control_Blink/LED_Control_Blink_Single_LED_Circuit_Diagram.png`\n- Circuit text: `LED_Control_Blink/LED_Control_Blink_Single_LED_Circuit_Diagram.txt`\n- Wiring: LED -> pin 8 through resistor, button -> pin 2 and GND\n- Working: press button once to start blinking, press again to stop\n\n## Three LED Variant\n- Sketch: `LED_Control_Blink/LED_Control_Blink_Three_LED.ino`\n- Code file: `LED_Control_Blink/LED_Control_Blink_Three_LED_Code.txt`\n- Circuit image: `LED_Control_Blink/LED_Control_Blink_Three_LED_Circuit_Diagram.png`\n- Circuit text: `LED_Control_Blink/LED_Control_Blink_Three_LED_Circuit_Diagram.txt`\n- Wiring: LEDs -> pins 8, 9, 10 through separate resistors, button -> pin 2 and GND\n- Wiring: all LED negative legs -> GND\n- Working: press button once to blink all three LEDs together, press again to stop\n\n## Note\n- `LED_Control_Blink/LED_Control_Blink.ino` remains the original single LED version.\n""", encoding='ascii')

(ROOT / 'Ultrasonic_Three_LED.md').write_text("""# Ultrasonic Sensor Variants\n\nThis exercise now has two LED output variants inside the same folder.\n\n## Single LED Variant\n- Sketch: `Ultrasonic_Three_LED/Ultrasonic_Single_LED.ino`\n- Code file: `Ultrasonic_Three_LED/Ultrasonic_Single_LED_Code.txt`\n- Circuit image: `Ultrasonic_Three_LED/Ultrasonic_Single_LED_Circuit_Diagram.png`\n- Circuit text: `Ultrasonic_Three_LED/Ultrasonic_Single_LED_Circuit_Diagram.txt`\n- Wiring: HC-SR04 uses pins 9 and 10, LED uses pin 8 through resistor\n- Working: LED turns ON when object distance is 15 cm or less\n\n## Three LED Variant\n- Sketch: `Ultrasonic_Three_LED/Ultrasonic_Three_LED.ino`\n- Code file: `Ultrasonic_Three_LED/Ultrasonic_Three_LED_Code.txt`\n- Circuit image: `Ultrasonic_Three_LED/Ultrasonic_Three_LED_Circuit_Diagram.png`\n- Circuit text: `Ultrasonic_Three_LED/Ultrasonic_Three_LED_Circuit_Diagram.txt`\n- Wiring: HC-SR04 uses pins 9 and 10, LEDs use pins 2, 3, 4 through separate resistors\n- Working: red for near, yellow for medium, green for far distance\n\n## Note\n- `Ultrasonic_Three_LED/Ultrasonic_Three_LED.ino` remains the original three LED version.\n""", encoding='ascii')

(ROOT / 'README.md').write_text("""# IOT Arduino Exercises\n\nThis project now includes single LED and three LED variants for every LED-based exercise.\n\n## LED Exercise Variants\n- `Blinking_LED/Blinking_LED_Single_LED.ino`\n- `Blinking_LED/Blinking_LED_Three_LED.ino`\n- `IR_Sensor/IR_Sensor_Single_LED.ino`\n- `IR_Sensor/IR_Sensor_Three_LED.ino`\n- `LED_Control_Blink/LED_Control_Blink_Single_LED.ino`\n- `LED_Control_Blink/LED_Control_Blink_Three_LED.ino`\n- `Ultrasonic_Three_LED/Ultrasonic_Single_LED.ino`\n- `Ultrasonic_Three_LED/Ultrasonic_Three_LED.ino`\n\n## Existing Non LED Exercises\n- `Moisture_Sensor_Pump/Moisture_Sensor_Pump.ino`\n- `Moisture_Sensor_Servo/Moisture_Sensor_Servo.ino`\n\n## How to Use\n1. Open the variant `.ino` file you want in Arduino IDE.\n2. Use the matching `_Code.txt` file if you need the code as a normal text file.\n3. Use the matching `_Circuit_Diagram.png` file for the circuit image.\n4. Use the matching `_Circuit_Diagram.txt` file for the text wiring view.\n5. Read the matching `.md` file for the summary of both variants.\n""", encoding='ascii')

print('LED variants created and docs updated.')
