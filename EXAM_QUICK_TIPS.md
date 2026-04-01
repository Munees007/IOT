# Exam Quick Tips

Use this as a fast wiring check before powering the board.

## LED
- Long leg = positive = anode
- Short leg = negative = cathode
- Positive leg goes to Arduino/NodeMCU pin through a `220 ohm` resistor
- Negative leg goes to `GND`

## Resistor
- Resistor has no positive or negative side
- You can connect it in either direction
- For LED, place it in series with the positive leg

## Push Button
- One side to input pin
- Other side to `GND` if using `INPUT_PULLUP`
- When using `INPUT_PULLUP`, pressed button usually reads `LOW`

## Buzzer / Pump / Servo / Sensor Ground
- `GND` of module should go to `GND` of Arduino/NodeMCU
- If parts use external power, grounds must be common

## Moisture Sensor
- `VCC` to `5V` or `3.3V` based on module
- `GND` to `GND`
- `AO` to analog pin when reading analog value
- `DO` to digital pin when using threshold output

## Ultrasonic Sensor
- `VCC` to power
- `GND` to `GND`
- `TRIG` to trigger pin
- `ECHO` to echo pin

## IR Sensor
- `VCC` to power
- `GND` to `GND`
- `OUT` to digital input pin

## Servo
- Red wire = `VCC`
- Brown/Black wire = `GND`
- Orange/Yellow wire = signal pin

## Relay / Pump
- Do not power a pump directly from Arduino pin
- Use relay or driver module
- Check external supply voltage carefully
- Keep `GND` common if needed by the module

## NodeMCU / ESP8266 LED Control with Blynk
- LED positive leg -> resistor -> `D1`
- LED negative leg -> `GND`
- Do not use Arduino Uno wiring for the Blynk sketch

## Fast Mistake Check
- LED not glowing: reverse LED once and test
- Sensor not working: check `VCC`, `GND`, and signal pin order
- Nothing responding: confirm board and `COM` port
- Code uploads but hardware fails: check common `GND`
- Blynk not working: check `Template ID`, `Auth Token`, Wi-Fi name, password, and `V0`
