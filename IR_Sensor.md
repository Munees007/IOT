# IR Sensor

This exercise now has two LED output variants.

## Single LED Variant
- Sketch: `IR_Sensor/IR_Sensor_Single_LED.ino`
- Code file: `IR_Sensor/IR_Sensor_Single_LED_Code.txt`
- Circuit image: `IR_Sensor/IR_Sensor_Single_LED_Circuit_Diagram.png`
- Circuit text: `IR_Sensor/IR_Sensor_Single_LED_Circuit_Diagram.txt`
- Wiring: IR OUT -> pin 2, LED -> pin 8 through resistor, LED negative -> GND
- Working: object detected turns one LED ON

## Three LED Variant
- Sketch: `IR_Sensor/IR_Sensor_Three_LED.ino`
- Code file: `IR_Sensor/IR_Sensor_Three_LED_Code.txt`
- Circuit image: `IR_Sensor/IR_Sensor_Three_LED_Circuit_Diagram.png`
- Circuit text: `IR_Sensor/IR_Sensor_Three_LED_Circuit_Diagram.txt`
- Wiring: IR OUT -> pin 2, LEDs -> pins 8, 9, 10 through separate resistors
- Wiring: all LED negative legs -> GND
- Working: object detected turns all three LEDs ON

## Note
- Many IR modules are active LOW. Change `objectDetectedState` to `HIGH` if your module works opposite.
- `IR_Sensor/IR_Sensor.ino` remains the original single LED version.
