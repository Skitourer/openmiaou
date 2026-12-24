/// Program of the head board: shows the face sent by the Raspberry Pi and reports petting.
/// Wi-Fi and Bluetooth are never started: the board only talks through its cable.

#include <cstdint>

#include "ears.hpp"
#include "esp_check.h"
#include "esp_task_wdt.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/queue.h"
#include "freertos/task.h"
#include "head_core/face_guard.hpp"
#include "link.hpp"
#include "screens.hpp"
#include "touch_pad.hpp"

namespace {

constexpr std::uint32_t kControlPeriod = 20;  // milliseconds, the pace of the servos
constexpr std::uint32_t kStepsPerStatus = 3;
constexpr std::uint32_t kScreenTaskStack = 6144;  // bytes

// Holds one face: a picture always shows the most recent one.
QueueHandle_t faces = nullptr;

std::uint32_t milliseconds() { return static_cast<std::uint32_t>(esp_timer_get_time() / 1000); }

/// Drawing takes longer than a control step, so it has its own task on the second core.
[[noreturn]] void run_screens(void* /*context*/) {
  screens::start();
  ESP_ERROR_CHECK(esp_task_wdt_add(nullptr));
  while (true) {
    head_core::Face face;
    if (xQueueReceive(faces, &face, pdMS_TO_TICKS(1000)) == pdTRUE) {
      screens::show(face);
    }
    ESP_ERROR_CHECK(esp_task_wdt_reset());
  }
}

[[noreturn]] void run_control() {
  head_core::FaceGuard guard;
  std::uint8_t last_sequence = 0;
  std::uint32_t steps = 0;
  TickType_t woken_at = xTaskGetTickCount();
  ESP_ERROR_CHECK(esp_task_wdt_add(nullptr));
  while (true) {
    const std::uint32_t now = milliseconds();
    if (const auto message = link::receive()) {
      guard.receive(message->face, now);
      last_sequence = message->sequence;
    }
    const head_core::Face& face = guard.step(now);
    if (guard.ears_powered()) {
      ears::turn(face.ear_left, face.ear_right);
    } else {
      ears::release();
    }
    xQueueOverwrite(faces, &face);
    const bool touched = touch_pad::is_touched();
    if (++steps % kStepsPerStatus == 0) {
      link::send({.last_sequence = last_sequence,
                  .touched = touched,
                  .link_lost = guard.link_lost(),
                  .rejected_frames = link::rejected_frames()});
    }
    ESP_ERROR_CHECK(esp_task_wdt_reset());
    vTaskDelayUntil(&woken_at, pdMS_TO_TICKS(kControlPeriod));
  }
}

}  // namespace

extern "C" void app_main() {
  faces = xQueueCreate(1, sizeof(head_core::Face));
  ESP_ERROR_CHECK(faces != nullptr ? ESP_OK : ESP_ERR_NO_MEM);
  ears::start();
  link::start();
  touch_pad::start();
  const BaseType_t created =
      xTaskCreatePinnedToCore(run_screens, "screens", kScreenTaskStack, nullptr, 2, nullptr, 1);
  ESP_ERROR_CHECK(created == pdPASS ? ESP_OK : ESP_ERR_NO_MEM);
  run_control();
}
