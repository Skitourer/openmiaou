#include "screens.hpp"

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <optional>
#include <span>

#include "board.hpp"
#include "driver/gpio.h"
#include "driver/ledc.h"
#include "esp_check.h"
#include "esp_heap_caps.h"
#include "esp_lcd_gc9a01.h"
#include "esp_lcd_panel_io.h"
#include "esp_lcd_panel_ops.h"
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "head_core/eye.hpp"

namespace screens {
namespace {

using head_core::kEyeSize;

// Careful start for 100 mm wires. About 20 pictures per second for both eyes. To be raised
// towards 80 MHz if the real wires allow it.
constexpr int kClock = 40'000'000;  // hertz
constexpr int kLinesPerTransfer = 24;
constexpr std::size_t kTransferPixels = kEyeSize * kLinesPerTransfer;
// Requirement S2: moderate light, to be adjusted on the real screens (test D5).
constexpr std::uint32_t kBacklightPercent = 60;

struct Transfer {
  std::uint16_t* pixels = nullptr;
  SemaphoreHandle_t free = nullptr;
};

// One is drawn while the other is sent.
std::array<Transfer, 2> transfers;

struct Screen {
  esp_lcd_panel_handle_t panel = nullptr;
  std::size_t next_done = 0;
};

std::array<Screen, 2> screens;
std::optional<head_core::Face> shown;

/// Transfers of one screen end in the order they were started, alternating between buffers.
bool on_transfer_done(esp_lcd_panel_io_handle_t /*io*/, esp_lcd_panel_io_event_data_t* /*event*/,
                      void* context) {
  auto& screen = *static_cast<Screen*>(context);
  BaseType_t woken = pdFALSE;
  xSemaphoreGiveFromISR(transfers[screen.next_done].free, &woken);
  screen.next_done = (screen.next_done + 1) % transfers.size();
  return woken == pdTRUE;
}

void start_backlight() {
  const ledc_timer_config_t timer = {.speed_mode = LEDC_LOW_SPEED_MODE,
                                     .duty_resolution = LEDC_TIMER_10_BIT,
                                     .timer_num = LEDC_TIMER_1,
                                     .freq_hz = 20'000,
                                     .clk_cfg = LEDC_AUTO_CLK};
  ESP_ERROR_CHECK(ledc_timer_config(&timer));
  const ledc_channel_config_t channel = {.gpio_num = board::kBacklight,
                                         .speed_mode = LEDC_LOW_SPEED_MODE,
                                         .channel = LEDC_CHANNEL_2,
                                         .timer_sel = LEDC_TIMER_1,
                                         .duty = kBacklightPercent * 1023 / 100,
                                         .hpoint = 0};
  ESP_ERROR_CHECK(ledc_channel_config(&channel));
}

void start_screen(Screen& screen, gpio_num_t select) {
  esp_lcd_panel_io_spi_config_t io_config = {};
  io_config.cs_gpio_num = select;
  io_config.dc_gpio_num = board::kScreenData;
  io_config.pclk_hz = kClock;
  io_config.trans_queue_depth = transfers.size();
  io_config.on_color_trans_done = on_transfer_done;
  io_config.user_ctx = &screen;
  io_config.lcd_cmd_bits = 8;
  io_config.lcd_param_bits = 8;
  esp_lcd_panel_io_handle_t io = nullptr;
  ESP_ERROR_CHECK(esp_lcd_new_panel_io_spi(board::kScreenBus, &io_config, &io));

  // The reset wire is a circuit on the board (R1, C2): both screens restart by command.
  esp_lcd_panel_dev_config_t panel_config = {};
  panel_config.reset_gpio_num = GPIO_NUM_NC;
  panel_config.rgb_ele_order = LCD_RGB_ELEMENT_ORDER_BGR;
  panel_config.bits_per_pixel = 16;
  ESP_ERROR_CHECK(esp_lcd_new_panel_gc9a01(io, &panel_config, &screen.panel));
  ESP_ERROR_CHECK(esp_lcd_panel_reset(screen.panel));
  ESP_ERROR_CHECK(esp_lcd_panel_init(screen.panel));
  ESP_ERROR_CHECK(esp_lcd_panel_invert_color(screen.panel, true));
  ESP_ERROR_CHECK(esp_lcd_panel_disp_on_off(screen.panel, true));
}

void draw_transfer(const head_core::Face& face, int first_line, std::uint16_t* pixels) {
  for (int line = 0; line < kLinesPerTransfer; ++line) {
    const std::span<std::uint16_t, kEyeSize> target(pixels + line * kEyeSize, kEyeSize);
    head_core::draw_eye_line(face, first_line + line, target);
    // The screen expects the high byte first.
    std::ranges::transform(target, target.begin(), std::byteswap<std::uint16_t>);
  }
}

void draw_screen(Screen& screen, const head_core::Face& face) {
  std::size_t next = 0;
  screen.next_done = 0;
  for (int line = 0; line < kEyeSize; line += kLinesPerTransfer) {
    const Transfer& transfer = transfers[next];
    next = (next + 1) % transfers.size();
    xSemaphoreTake(transfer.free, portMAX_DELAY);
    draw_transfer(face, line, transfer.pixels);
    ESP_ERROR_CHECK(esp_lcd_panel_draw_bitmap(screen.panel, 0, line, kEyeSize,
                                              line + kLinesPerTransfer, transfer.pixels));
  }
  // Wait for the end before the other screen uses the same buffers.
  for (const Transfer& transfer : transfers) {
    xSemaphoreTake(transfer.free, portMAX_DELAY);
    xSemaphoreGive(transfer.free);
  }
}

}  // namespace

void start() {
  static_assert(kEyeSize % kLinesPerTransfer == 0);
  for (Transfer& transfer : transfers) {
    transfer.pixels = static_cast<std::uint16_t*>(
        heap_caps_malloc(kTransferPixels * sizeof(std::uint16_t), MALLOC_CAP_DMA));
    transfer.free = xSemaphoreCreateBinary();
    ESP_ERROR_CHECK(transfer.pixels != nullptr && transfer.free != nullptr ? ESP_OK
                                                                           : ESP_ERR_NO_MEM);
    xSemaphoreGive(transfer.free);
  }
  spi_bus_config_t bus = {};
  bus.mosi_io_num = board::kScreenMosi;
  bus.miso_io_num = GPIO_NUM_NC;
  bus.sclk_io_num = board::kScreenClock;
  bus.quadwp_io_num = GPIO_NUM_NC;
  bus.quadhd_io_num = GPIO_NUM_NC;
  bus.max_transfer_sz = kTransferPixels * sizeof(std::uint16_t);
  ESP_ERROR_CHECK(spi_bus_initialize(board::kScreenBus, &bus, SPI_DMA_CH_AUTO));
  start_screen(screens[0], board::kScreenLeft);
  start_screen(screens[1], board::kScreenRight);
  // Lit once the first picture is there, so that no random pixels flash.
  show({});
  start_backlight();
}

void show(const head_core::Face& face) {
  head_core::Face visible = face;
  visible.ear_left = 0.0F;
  visible.ear_right = 0.0F;
  if (visible == shown) {
    return;
  }
  for (Screen& screen : screens) {
    draw_screen(screen, visible);
  }
  shown = visible;
}

}  // namespace screens
