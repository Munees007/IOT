from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r'f:\Intresting Projects\IOT')

DIAGRAMS = [
    {
        'slug': 'Blinking_LED',
        'title': 'Three LED Sequential Blink Circuit Diagram',
        'left_title': 'Arduino Uno',
        'right_title': 'Three LEDs',
        'rows': [
            ('D8', '220 ohm resistor -> LED 1 anode (+)', '#dc2626'),
            ('D9', '220 ohm resistor -> LED 2 anode (+)', '#ca8a04'),
            ('D10', '220 ohm resistor -> LED 3 anode (+)', '#16a34a'),
            ('GND', 'All LED cathodes (-)', '#475569'),
        ],
    },
    {
        'slug': 'Ultrasonic_Three_LED',
        'title': 'Ultrasonic Sensor with Three LEDs',
        'left_title': 'Arduino Uno',
        'right_title': 'HC-SR04 / LEDs',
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
    {
        'slug': 'IR_Sensor',
        'title': 'IR Sensor Circuit Diagram',
        'left_title': 'Arduino Uno',
        'right_title': 'IR Sensor / LED',
        'rows': [
            ('5V', 'IR sensor VCC', '#f59e0b'),
            ('GND', 'IR sensor GND', '#16a34a'),
            ('D2', 'IR sensor OUT', '#1d4ed8'),
            ('D8', '220 ohm resistor -> LED anode (+)', '#dc2626'),
            ('GND', 'LED cathode (-)', '#475569'),
        ],
    },
    {
        'slug': 'Moisture_Sensor_Pump',
        'title': 'Moisture Sensor with Pump Circuit Diagram',
        'left_title': 'Arduino Uno',
        'right_title': 'Moisture Sensor / Relay / Pump',
        'rows': [
            ('5V', 'Moisture sensor VCC', '#f59e0b'),
            ('GND', 'Moisture sensor GND', '#16a34a'),
            ('A0', 'Moisture sensor AO', '#1d4ed8'),
            ('D7', 'Relay IN', '#9333ea'),
            ('5V', 'Relay VCC', '#f59e0b'),
            ('GND', 'Relay GND', '#16a34a'),
            ('External +', 'Relay COM', '#b45309'),
            ('Relay NO', 'Pump positive', '#dc2626'),
            ('Pump negative', 'External -', '#475569'),
        ],
    },
    {
        'slug': 'Moisture_Sensor_Servo',
        'title': 'Moisture Sensor with Servo Circuit Diagram',
        'left_title': 'Arduino Uno',
        'right_title': 'Moisture Sensor / Servo',
        'rows': [
            ('5V', 'Moisture sensor VCC', '#f59e0b'),
            ('GND', 'Moisture sensor GND', '#16a34a'),
            ('A0', 'Moisture sensor AO', '#1d4ed8'),
            ('5V', 'Servo red wire', '#dc2626'),
            ('GND', 'Servo brown/black wire', '#475569'),
            ('D9', 'Servo signal wire', '#9333ea'),
        ],
    },
    {
        'slug': 'LED_Control_Blink',
        'title': 'LED Control with Blink Circuit Diagram',
        'left_title': 'Arduino Uno',
        'right_title': 'LED / Push Button',
        'rows': [
            ('D8', '220 ohm resistor -> LED anode (+)', '#dc2626'),
            ('GND', 'LED cathode (-)', '#475569'),
            ('D2', 'Push button one side', '#1d4ed8'),
            ('GND', 'Push button other side', '#16a34a'),
        ],
    },
]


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

    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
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


def make_diagram(spec):
    row_count = len(spec['rows'])
    width = 1600
    height = max(900, 260 + row_count * 78)
    image = Image.new('RGB', (width, height), '#f8fafc')
    draw = ImageDraw.Draw(image)

    title_font = load_font(40, bold=True)
    subtitle_font = load_font(24, bold=True)
    text_font = load_font(24)
    small_font = load_font(18)

    draw.rectangle((0, 0, width, 120), fill='#dbeafe')
    draw.text((70, 32), spec['title'], font=title_font, fill='#0f172a')
    draw.text((70, 78), 'Generated project circuit image', font=small_font, fill='#334155')

    left_box = (70, 170, 520, height - 80)
    right_box = (1080, 170, 1530, height - 80)
    rounded_box(draw, left_box, 28, '#ffffff', '#94a3b8')
    rounded_box(draw, right_box, 28, '#ffffff', '#94a3b8')

    draw.text((left_box[0] + 30, left_box[1] + 24), spec['left_title'], font=subtitle_font, fill='#0f172a')
    draw.text((right_box[0] + 30, right_box[1] + 24), spec['right_title'], font=subtitle_font, fill='#0f172a')

    start_y = 260
    line_gap = 78
    left_text_x = 120
    right_text_x = 1120
    arrow_start_x = 410
    arrow_end_x = 1070

    for idx, (left_label, right_label, color) in enumerate(spec['rows']):
        y = start_y + idx * line_gap
        rounded_box(draw, (left_box[0] + 28, y - 18, left_box[0] + 180, y + 26), 14, '#e2e8f0', '#cbd5e1', 2)
        draw.text((left_text_x, y - 8), left_label, font=text_font, fill='#0f172a')
        draw_arrow(draw, (arrow_start_x, y + 4), (arrow_end_x, y + 4), color)
        rounded_box(draw, (right_box[0] + 24, y - 18, right_box[2] - 24, y + 26), 14, '#f8fafc', '#cbd5e1', 2)
        draw.text((right_text_x, y - 8), right_label, font=text_font, fill='#0f172a')

    draw.text((70, height - 48), 'Pin mapping image for Arduino IDE project files', font=small_font, fill='#475569')

    output = ROOT / spec['slug'] / f"{spec['slug']}_Circuit_Diagram.png"
    image.save(output)
    return output


if __name__ == '__main__':
    for spec in DIAGRAMS:
        path = make_diagram(spec)
        print(path)
