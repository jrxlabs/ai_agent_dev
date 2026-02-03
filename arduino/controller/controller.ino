/*
 * controller.ino
 * Listens for serial commands in the format PIN:<num>:<ON|OFF>
 * and drives the corresponding digital output.
 */

// Pins that this sketch will configure as OUTPUT.
const int OUTPUT_PINS[] = {7, 8, 13};
const int NUM_OUTPUT_PINS = sizeof(OUTPUT_PINS) / sizeof(OUTPUT_PINS[0]);

String inputBuffer = "";

// -------------------------------------------------------------------
// Helpers
// -------------------------------------------------------------------

bool isOutputPin(int pin) {
    for (int i = 0; i < NUM_OUTPUT_PINS; i++) {
        if (OUTPUT_PINS[i] == pin) return true;
    }
    return false;
}

void handleCommand(const String &cmd) {
    // Expected format: PIN:<number>:<ON|OFF>
    if (!cmd.startsWith("PIN:")) {
        Serial.println("ERR:unknown command");
        return;
    }

    int firstColon  = cmd.indexOf(':');
    int secondColon = cmd.indexOf(':', firstColon + 1);
    if (firstColon < 0 || secondColon < 0) {
        Serial.println("ERR:bad format");
        return;
    }

    String pinStr   = cmd.substring(firstColon + 1, secondColon);
    String stateStr = cmd.substring(secondColon + 1);
    stateStr.trim();

    int pin = pinStr.toInt();
    if (pin == 0 && pinStr != "0") {
        Serial.println("ERR:invalid pin");
        return;
    }

    if (!isOutputPin(pin)) {
        Serial.println("ERR:pin not configured");
        return;
    }

    if (stateStr == "ON") {
        digitalWrite(pin, HIGH);
        Serial.println("OK");
    } else if (stateStr == "OFF") {
        digitalWrite(pin, LOW);
        Serial.println("OK");
    } else {
        Serial.println("ERR:invalid state");
    }
}

// -------------------------------------------------------------------
// Arduino entry points
// -------------------------------------------------------------------

void setup() {
    Serial.begin(9600);
    for (int i = 0; i < NUM_OUTPUT_PINS; i++) {
        pinMode(OUTPUT_PINS[i], OUTPUT);
        digitalWrite(OUTPUT_PINS[i], LOW);
    }
}

void loop() {
    while (Serial.available()) {
        char c = (char)Serial.read();
        if (c == '\n') {
            inputBuffer.trim();
            if (inputBuffer.length() > 0) {
                handleCommand(inputBuffer);
            }
            inputBuffer = "";
        } else {
            inputBuffer += c;
        }
    }
}
