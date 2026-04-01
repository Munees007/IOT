# Moisture Sensor with Servo Motor

## Components
- Arduino Uno
- Soil moisture sensor module
- Servo motor (SG90 or similar)
- Jumper wires

## Connections
- Moisture sensor VCC -> 5V
- Moisture sensor GND -> GND
- Moisture sensor AO -> A0
- Servo red wire -> 5V
- Servo brown or black wire -> GND
- Servo orange or yellow wire -> pin 9

## Circuit Diagram
```text
Arduino Uno                     Moisture Sensor / Servo
-----------                     --------------------------------
5V  ------------------------->  Moisture sensor VCC
GND ------------------------->  Moisture sensor GND
A0  ------------------------->  Moisture sensor AO
5V  ------------------------->  Servo red wire
GND ------------------------->  Servo brown/black wire
D9  ------------------------->  Servo signal wire
```

## Circuit Diagram File
- PNG image: `Moisture_Sensor_Servo/Moisture_Sensor_Servo_Circuit_Diagram.png`
- Text diagram: `Moisture_Sensor_Servo/Moisture_Sensor_Servo_Circuit_Diagram.txt`

## Circuit Steps
1. Connect the moisture sensor to 5V, GND, and A0.
2. Connect the servo signal wire to pin 9.
3. Connect the servo power wires to 5V and GND.
4. Insert the moisture sensor into the soil.

## Working
- If soil is dry, the servo moves to 90 degrees.
- If soil is wet enough, the servo returns to 0 degrees.

## Note
- If the servo jitters, use a separate 5V supply for the servo and connect grounds together.
- Adjust `dryThreshold`, `openAngle`, and `closedAngle` as needed.

## Code Files
- Arduino IDE sketch: `Moisture_Sensor_Servo/Moisture_Sensor_Servo.ino`
- Normal text code file: `Moisture_Sensor_Servo/Moisture_Sensor_Servo_Code.txt`
