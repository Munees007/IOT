# Blynk Setup Guide for LED Control

Use this guide with `LED_Control_Blink/LED_Control_Blink.ino`.

## 1. Create a Blynk Account
1. Sign in to Blynk.
2. Turn on `Developer Mode` in your profile.

## 2. Create a Template
1. Open `Blynk.Console`.
2. Go to `Developer Zone -> My Templates -> + New Template`.
3. Create the template with these values:
   - Name: `LED Control`
   - Hardware: `ESP8266`
   - Connection Type: `WiFi`
4. Save it.
5. Copy these values from the template:
   - `Template ID`
   - `Template Name`

## 3. Create the Datastream
1. Open your template.
2. Go to `Datastreams`.
3. Add a new datastream with these values:
   - Type: `Virtual Pin`
   - Name: `LED`
   - Pin: `V0`
   - Data Type: `Integer`
   - Min: `0`
   - Max: `1`
   - Default: `0`
4. Save the datastream.

## 4. Create a Device
1. Go to `Devices -> + New Device`.
2. Choose `From Template`.
3. Select the `LED Control` template.
4. Give the device a name, for example `NodeMCU LED`.
5. Open the device page.
6. In `Device Info`, copy the `Auth Token`.

## 5. Set Up the Mobile App
1. Open the Blynk mobile app.
2. Make sure `Developer Mode` is enabled.
3. Open your `LED Control` template or device dashboard.
4. Add a `Button` widget.
5. Bind the button to datastream `V0`.
6. Set button mode to `Switch`.
7. Save the dashboard.

## 6. Install Arduino IDE Requirements
### Install Blynk Library
1. Open Arduino IDE.
2. Go to `Sketch -> Include Library -> Manage Libraries`.
3. Search for `Blynk`.
4. Install the official Blynk library.

### Install ESP8266 Board Package
1. Open `File -> Preferences`.
2. In `Additional Boards Manager URLs`, add:

```text
http://arduino.esp8266.com/stable/package_esp8266com_index.json
```

3. Open `Tools -> Board -> Boards Manager`.
4. Search for `esp8266`.
5. Install the ESP8266 board package.
6. Select `NodeMCU 1.0 (ESP-12E Module)` or your matching ESP8266 board.

## 7. Update the Code
Open `LED_Control_Blink/LED_Control_Blink.ino` and replace the placeholders:

```cpp
#define BLYNK_TEMPLATE_ID "TMPLxxxxxx"
#define BLYNK_TEMPLATE_NAME "LED Control"
#define BLYNK_AUTH_TOKEN "YourAuthToken"

char ssid[] = "YourWiFiName";
char pass[] = "YourWiFiPassword";
```

Replace them with:
- Your real `Template ID`
- Your real `Template Name`
- Your device `Auth Token`
- Your Wi-Fi name
- Your Wi-Fi password

## 8. Wiring
- `D1` -> `220 ohm resistor` -> LED positive leg
- LED negative leg -> `GND`

## 9. Upload and Test
1. Connect the NodeMCU / ESP8266 board.
2. Select the correct port in Arduino IDE.
3. Upload the sketch.
4. Open the Blynk app.
5. Press the button widget on `V0`.
6. The LED should turn ON and OFF.

## Important Notes
- `Template ID` comes from the template.
- `Auth Token` comes from the device.
- The app button and code must both use `V0`.
- This sketch is for `ESP8266`, not Arduino Uno.

## Official References
- Template quick setup: <https://docs.blynk.io/en/getting-started/template-quick-setup>
- Datastreams: <https://docs.blynk.io/en/blynk.console/templates/datastreams>
- Button widget: <https://docs.blynk.io/en/blynk.apps/widgets-controllers/button>
- Manual device activation: <https://docs.blynk.io/en/getting-started/activating-devices/manual-device-activation>
- Blynk library installation: <https://docs.blynk.io/en/blynk-library-firmware-api/installation/install-blynk-library-in-arduino-ide>
- ESP8266 core installation: <https://docs.blynk.io/en/blynk-library-firmware-api/installation/install-esp8266-core-for-arduino-ide>
