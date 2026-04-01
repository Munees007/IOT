# Moisture Sensor with Pump

## Components
- Arduino Uno
- Soil moisture sensor module
- 1 relay module
- 1 small DC water pump
- External power supply for the pump
- Jumper wires

## Important Safety Note
- Do not connect the pump directly to an Arduino pin.
- Use the pump through a relay module or proper motor driver.
- Keep Arduino GND and external supply GND common if your module requires it.

## Connections
- Moisture sensor VCC -> 5V
- Moisture sensor GND -> GND
- Moisture sensor AO -> A0
- Relay IN -> pin 7
- Relay VCC -> 5V
- Relay GND -> GND
- Pump connected through relay COM and NO terminals
- Pump power from external supply

## Circuit Diagram
```text
Arduino Uno                     Moisture Sensor / Relay / Pump
-----------                     -----------------------------------------------
5V  ------------------------->  Moisture sensor VCC
GND ------------------------->  Moisture sensor GND
A0  ------------------------->  Moisture sensor AO
D7  ------------------------->  Relay IN
5V  ------------------------->  Relay VCC
GND ------------------------->  Relay GND
External + supply ----------->  Relay COM
Relay NO -------------------->  Pump positive
Pump negative --------------->  External - supply
```

## Circuit Diagram File
- PNG image: `Moisture_Sensor_Pump/Moisture_Sensor_Pump_Circuit_Diagram.png`
- Text diagram: `Moisture_Sensor_Pump/Moisture_Sensor_Pump_Circuit_Diagram.txt`

## Circuit Steps
1. Connect the soil moisture sensor to 5V, GND, and A0.
2. Connect the relay module to pin 7, 5V, and GND.
3. Wire the pump through the relay contacts using an external power supply.
4. Put the sensor probes into the soil.

## Working
- Dry soil gives a higher reading in this example.
- If the reading is above `500`, the pump turns ON.
- If the reading is `500` or below, the pump turns OFF.

## Note
- Many relay modules are active LOW, which is already handled in the sketch.
- If your sensor values are very different, adjust `dryThreshold`.

## Code Files
- Arduino IDE sketch: `Moisture_Sensor_Pump/Moisture_Sensor_Pump.ino`
- Normal text code file: `Moisture_Sensor_Pump/Moisture_Sensor_Pump_Code.txt`
