// ESP32-CAM (AI Thinker) COMO CÁMARA WIFI PARA LA PC
// Placa en el Arduino IDE: "AI Thinker ESP32-CAM".
// Después de conectarse muestra en el Monitor Serie (115200) la dirección:
//   http://192.168.x.x/foto.jpg?clave=LA_TUYA
// Solo para la red de casa: no abras este puerto a internet.

#include "esp_camera.h"
#include <WiFi.h>
#include <WebServer.h>
#include "secretos.h"

WebServer servidor(80);

bool iniciarCamara() {
  camera_config_t c = {};
  // Conexiones internas de la placa AI Thinker (no se cambian).
  c.pin_pwdn = 32;  c.pin_reset = -1; c.pin_xclk = 0;
  c.pin_sccb_sda = 26; c.pin_sccb_scl = 27;
  c.pin_d7 = 35; c.pin_d6 = 34; c.pin_d5 = 39; c.pin_d4 = 36;
  c.pin_d3 = 21; c.pin_d2 = 19; c.pin_d1 = 18; c.pin_d0 = 5;
  c.pin_vsync = 25; c.pin_href = 23; c.pin_pclk = 22;
  c.ledc_channel = LEDC_CHANNEL_0;
  c.ledc_timer = LEDC_TIMER_0;
  c.xclk_freq_hz = 20000000;
  c.pixel_format = PIXFORMAT_JPEG;
  c.frame_size = FRAMESIZE_QVGA;       // 320x240: poca resolución, más rápido
  c.jpeg_quality = 12;
  c.fb_count = psramFound() ? 2 : 1;
  c.fb_location = psramFound() ? CAMERA_FB_IN_PSRAM : CAMERA_FB_IN_DRAM;
  c.grab_mode = psramFound() ? CAMERA_GRAB_LATEST : CAMERA_GRAB_WHEN_EMPTY;
  return esp_camera_init(&c) == ESP_OK;
}

void enviarFoto() {
  if (servidor.arg("clave") != CLAVE_FOTO) {
    servidor.send(403, "text/plain", "Clave incorrecta");
    return;
  }
  camera_fb_t* foto = esp_camera_fb_get();
  if (foto == NULL) {
    servidor.send(503, "text/plain", "La camara fallo");
    return;
  }
  servidor.sendHeader("Cache-Control", "no-store");
  servidor.setContentLength(foto->len);
  servidor.send(200, "image/jpeg", "");
  servidor.client().write(foto->buf, foto->len);
  esp_camera_fb_return(foto);
}

void detener(const char* motivo) {
  Serial.println(motivo);
  while (true) delay(1000);
}

void setup() {
  Serial.begin(115200);
  if (strlen(CLAVE_FOTO) < 8) detener("Escribe una CLAVE_FOTO de 8 o mas en secretos.h");
  if (!iniciarCamara()) detener("No funciona la camara: revisa el cable plano y los 5 V");

  WiFi.begin(WIFI_NOMBRE, WIFI_CLAVE);
  Serial.print("Conectando");
  unsigned long inicio = millis();
  while (WiFi.status() != WL_CONNECTED) {
    if (millis() - inicio > 30000) detener("\nNo conecta: revisa secretos.h y que sea WiFi 2.4 GHz");
    delay(500);
    Serial.print(".");
  }
  servidor.on("/foto.jpg", enviarFoto);
  servidor.begin();
  Serial.print("\nListo: http://");
  Serial.print(WiFi.localIP());
  Serial.println("/foto.jpg?clave=LA_TUYA");
}

void loop() {
  servidor.handleClient();
  delay(1);
}
