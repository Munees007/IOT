# LED Control with Blynk

This exercise folder includes the original LED control exercise, and the main sketch now uses Blynk for app-based LED control.

## Single LED Variant
- Sketch: `LED_Control_Blink/LED_Control_Blink_Single_LED.ino`
- Code file: `LED_Control_Blink/LED_Control_Blink_Single_LED_Code.txt`
- Circuit image: `LED_Control_Blink/LED_Control_Blink_Single_LED_Circuit_Diagram.png`
- Circuit text: `LED_Control_Blink/LED_Control_Blink_Single_LED_Circuit_Diagram.txt`
- Wiring: LED -> pin 8 through resistor, button -> pin 2 and GND
- Working: press button once to start blinking, press again to stop

## Three LED Variant
- Sketch: `LED_Control_Blink/LED_Control_Blink_Three_LED.ino`
- Code file: `LED_Control_Blink/LED_Control_Blink_Three_LED_Code.txt`
- Circuit image: `LED_Control_Blink/LED_Control_Blink_Three_LED_Circuit_Diagram.png`
- Circuit text: `LED_Control_Blink/LED_Control_Blink_Three_LED_Circuit_Diagram.txt`
- Wiring: LEDs -> pins 8, 9, 10 through separate resistors, button -> pin 2 and GND
- Wiring: all LED negative legs -> GND
- Working: press button once to blink all three LEDs together, press again to stop

## Main Blynk Sketch
- Sketch: `LED_Control_Blink/LED_Control_Blink.ino`
- Code file: `LED_Control_Blink/LED_Control_Blink_Code.txt`
- Board: NodeMCU ESP8266
- Wiring: LED anode -> D1 through 220 ohm resistor, LED cathode -> GND
- Blynk app: add a button widget on virtual pin `V0`
- Update `BLYNK_TEMPLATE_ID`, `BLYNK_AUTH_TOKEN`, Wi-Fi name, and password before uploading
