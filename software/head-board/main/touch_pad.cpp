#include "touch_pad.hpp"

#include <cstdint>

#include "board.hpp"
#include "driver/touch_sens.h"
#include "esp_check.h"
#include "head_core/touch.hpp"

namespace touch_pad {
namespace {

constexpr int kFirstScans = 3;
constexpr int kScanTimeout = 2000;  // milliseconds

touch_channel_handle_t channel = nullptr;
head_core::TouchDetector detector;

}  // namespace

void start() {
  touch_sensor_sample_config_t sample =
      TOUCH_SENSOR_V2_DEFAULT_SAMPLE_CONFIG(500, TOUCH_VOLT_LIM_L_0V5, TOUCH_VOLT_LIM_H_2V2);
  const touch_sensor_config_t config = TOUCH_SENSOR_DEFAULT_BASIC_CONFIG(1, &sample);
  touch_sensor_handle_t sensor = nullptr;
  ESP_ERROR_CHECK(touch_sensor_new_controller(&config, &sensor));
  touch_channel_config_t channel_config = {};
  // The threshold of the chip is only used to freeze the untouched level during a touch.
  channel_config.active_thresh[0] = 500;
  channel_config.charge_speed = TOUCH_CHARGE_SPEED_7;
  channel_config.init_charge_volt = TOUCH_INIT_CHARGE_VOLT_DEFAULT;
  ESP_ERROR_CHECK(
      touch_sensor_new_channel(sensor, board::kTouchChannel, &channel_config, &channel));
  const touch_sensor_filter_config_t filter = TOUCH_SENSOR_DEFAULT_FILTER_CONFIG();
  ESP_ERROR_CHECK(touch_sensor_config_filter(sensor, &filter));
  ESP_ERROR_CHECK(touch_sensor_enable(sensor));
  for (int scan = 0; scan < kFirstScans; ++scan) {
    ESP_ERROR_CHECK(touch_sensor_trigger_oneshot_scanning(sensor, kScanTimeout));
  }
  ESP_ERROR_CHECK(touch_sensor_start_continuous_scanning(sensor));
}

bool is_touched() {
  std::uint32_t reading = 0;
  std::uint32_t untouched = 0;
  ESP_ERROR_CHECK(touch_channel_read_data(channel, TOUCH_CHAN_DATA_TYPE_SMOOTH, &reading));
  ESP_ERROR_CHECK(touch_channel_read_data(channel, TOUCH_CHAN_DATA_TYPE_BENCHMARK, &untouched));
  return detector.update(reading, untouched);
}

}  // namespace touch_pad
