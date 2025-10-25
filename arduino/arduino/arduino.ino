#include <WiFi.h>
#include "ThingSpeak.h"
#include "DHT.h"

#define DHTPIN 33
#define DHTTYPE DHT11
#define MOISTURE_PIN 34
#define FLOW_PIN 35

const char* ssid = "YOUR_WIFI_NAME";
const char* password = "YOUR_WIFI_PASSWORD";

unsigned long myChannelNumber = YOUR_CHANNEL_ID;
const char* myWriteAPIKey = "YOUR_WRITE_API_KEY";

WiFiClient client;
DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi");
  
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  
  Serial.println("\nConnected to WiFi!");
  ThingSpeak.begin(client);
  dht.begin();
}

void loop() {
  float temp = dht.readTemperature();
  int moisture = analogRead(MOISTURE_PIN);
  int flow = analogRead(FLOW_PIN);

  if (isnan(temp)) {
    Serial.println("Failed to read from DHT sensor!");
    return;
  }

  // Normalize readings
  float moisturePercent = map(moisture, 0, 4095, 0, 100);
  float flowLevel = map(flow, 0, 4095, 0, 100);

  Serial.println("----- SmartSan Pad Data -----");
  Serial.print("Temperature (°C): "); Serial.println(temp);
  Serial.print("Moisture (%): "); Serial.println(moisturePercent);
  Serial.print("Flow Level (%): "); Serial.println(flowLevel);

  // Send to ThingSpeak
  ThingSpeak.setField(1, temp);
  ThingSpeak.setField(2, moisturePercent);
  ThingSpeak.setField(3, flowLevel);

  int status = ThingSpeak.writeFields(myChannelNumber, myWriteAPIKey);
  if (status == 200) Serial.println("Data sent successfully!");
  else Serial.println("Error sending data.");

  delay(15000); // update every 15 sec
}
