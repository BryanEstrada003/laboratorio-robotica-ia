// PROYECTO 5, PASO 4 - LA IA DENTRO DE LA ESP32-CAM (sin computadora)
//
// Antes de compilar:
//  1. Entrena el modelo en Edge Impulse e instala la biblioteca .zip que genera.
//  2. Cambia el nombre de este #include por el de TU proyecto.
//  3. Usa el paquete "esp32 by Espressif" versión 2.0.17 y la placa AI Thinker.
//
// La ESP32-CAM envía las mismas órdenes que la PC (SERVO 40, COLOR AZUL...),
// así que el Arduino sigue usando robot_base.ino sin cambios.

#include <reciclaje_inferencing.h>
#include "edge-impulse-sdk/dsp/image/image.hpp"
#include "esp_camera.h"

const int ANCHO = 320;
const int ALTO = 240;
const float SEGURIDAD_MINIMA = 0.75;
const int REPETICIONES = 3;
const unsigned long MS_ABIERTA = 1500;

uint8_t* pixeles = NULL;  // foto completa en colores, guardada en la PSRAM
String anterior = "";
int veces = 0;
bool lista = true;

bool iniciarCamara() {
  camera_config_t c = {};
  c.pin_pwdn = 32;  c.pin_reset = -1; c.pin_xclk = 0;
  c.pin_sccb_sda = 26; c.pin_sccb_scl = 27;
  c.pin_d7 = 35; c.pin_d6 = 34; c.pin_d5 = 39; c.pin_d4 = 36;
  c.pin_d3 = 21; c.pin_d2 = 19; c.pin_d1 = 18; c.pin_d0 = 5;
  c.pin_vsync = 25; c.pin_href = 23; c.pin_pclk = 22;
  c.ledc_channel = LEDC_CHANNEL_0;
  c.ledc_timer = LEDC_TIMER_0;
  c.xclk_freq_hz = 20000000;
  c.pixel_format = PIXFORMAT_JPEG;
  c.frame_size = FRAMESIZE_QVGA;
  c.jpeg_quality = 12;
  c.fb_count = 1;
  c.fb_location = CAMERA_FB_IN_PSRAM;
  c.grab_mode = CAMERA_GRAB_WHEN_EMPTY;
  return esp_camera_init(&c) == ESP_OK;
}

// Edge Impulse pide los píxeles por partes, como números 0xRRGGBB.
int darPixeles(size_t desde, size_t cuantos, float* salida) {
  size_t i = desde * 3;
  for (size_t n = 0; n < cuantos; n++, i += 3) {
    // La cámara los entrega en orden azul, verde, rojo.
    salida[n] = (pixeles[i + 2] << 16) + (pixeles[i + 1] << 8) + pixeles[i];
  }
  return 0;
}

String clasificar() {
  camera_fb_t* foto = esp_camera_fb_get();
  if (foto == NULL) return "";
  bool bien = fmt2rgb888(foto->buf, foto->len, PIXFORMAT_JPEG, pixeles);
  esp_camera_fb_return(foto);
  if (!bien) return "";

  // Recorta el centro y lo reduce al tamaño del modelo (96x96).
  ei::image::processing::crop_and_interpolate_rgb888(
      pixeles, ANCHO, ALTO, pixeles,
      EI_CLASSIFIER_INPUT_WIDTH, EI_CLASSIFIER_INPUT_HEIGHT);

  ei::signal_t senal;
  senal.total_length = EI_CLASSIFIER_INPUT_WIDTH * EI_CLASSIFIER_INPUT_HEIGHT;
  senal.get_data = &darPixeles;
  ei_impulse_result_t resultado = {};
  if (run_classifier(&senal, &resultado, false) != EI_IMPULSE_OK) return "";

  int mejor = 0;
  for (int i = 1; i < EI_CLASSIFIER_LABEL_COUNT; i++) {
    if (resultado.classification[i].value > resultado.classification[mejor].value) mejor = i;
  }
  if (resultado.classification[mejor].value < SEGURIDAD_MINIMA) return "";
  return String(resultado.classification[mejor].label);
}

void setup() {
  Serial.begin(115200);
  pixeles = (uint8_t*)ps_malloc(ANCHO * ALTO * 3);
  if (pixeles == NULL || !iniciarCamara()) {
    while (true) { Serial.println("FALLO CAMARA O PSRAM"); delay(3000); }
  }
  Serial.println();
  Serial.println("SERVO 90");
}

void loop() {
  String clase = clasificar();
  veces = (clase == anterior) ? veces + 1 : 1;
  anterior = clase;
  if (clase == "" || veces < REPETICIONES) return;

  if (clase == "vacio") {
    if (!lista) Serial.println("COLOR APAGADO");
    lista = true;
  } else if (lista) {
    lista = false;
    Serial.println(clase == "tapa" ? "COLOR AZUL" : "COLOR VERDE");
    Serial.println(clase == "tapa" ? "SERVO 40" : "SERVO 140");
    delay(MS_ABIERTA);
    Serial.println("SERVO 90");
  }
}
