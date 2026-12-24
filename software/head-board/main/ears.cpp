#include "ears.hpp"

#include <array>
#include <cstdint>

#include "board.hpp"
#include "driver/ledc.h"
#include "esp_check.h"

namespace ears {
namespace {

constexpr std::uint32_t kPeriod = 20'000;  // microseconds, 50 pulses per second
constexpr ledc_timer_bit_t kResolution = LEDC_TIMER_14_BIT;
constexpr float kCenterPulse = 1500.0F;  // microseconds
// FS90MG datasheet: about 120 degrees from 900 to 2100 microseconds. To be measured.
constexpr float kPulsePerDegree = 10.0F;

struct Ear {
  ledc_channel_t channel;
  gpio_num_t pin;
  // The two servos face each other. Direction to be checked on the real head.
  float direction;
};

constexpr Ear kLeft{LEDC_CHANNEL_0, board::kEarLeft, 1.0F};
constexpr Ear kRight{LEDC_CHANNEL_1, board::kEarRight, -1.0F};

void set_pulse(const Ear& ear, float microseconds) {
  const float steps = static_cast<float>(1U << kResolution);
  const auto duty = static_cast<std::uint32_t>(microseconds * steps / static_cast<float>(kPeriod));
  ESP_ERROR_CHECK(ledc_set_duty(LEDC_LOW_SPEED_MODE, ear.channel, duty));
  ESP_ERROR_CHECK(ledc_update_duty(LEDC_LOW_SPEED_MODE, ear.channel));
}

}  // namespace

void start() {
  const ledc_timer_config_t timer = {.speed_mode = LEDC_LOW_SPEED_MODE,
                                     .duty_resolution = kResolution,
                                     .timer_num = LEDC_TIMER_0,
                                     .freq_hz = 1'000'000 / kPeriod,
                                     .clk_cfg = LEDC_AUTO_CLK};
  ESP_ERROR_CHECK(ledc_timer_config(&timer));
  for (const Ear& ear : {kLeft, kRight}) {
    const ledc_channel_config_t channel = {.gpio_num = ear.pin,
                                           .speed_mode = LEDC_LOW_SPEED_MODE,
                                           .channel = ear.channel,
                                           .timer_sel = LEDC_TIMER_0,
                                           .duty = 0,
                                           .hpoint = 0};
    ESP_ERROR_CHECK(ledc_channel_config(&channel));
  }
}

void turn(float left, float right) {
  set_pulse(kLeft, kCenterPulse + left * kLeft.direction * kPulsePerDegree);
  set_pulse(kRight, kCenterPulse + right * kRight.direction * kPulsePerDegree);
}

void release() {
  set_pulse(kLeft, 0.0F);
  set_pulse(kRight, 0.0F);
}

}  // namespace ears
