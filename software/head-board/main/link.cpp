#include "link.hpp"

#include <array>

#include "board.hpp"
#include "driver/uart.h"
#include "esp_check.h"

namespace link {
namespace {

constexpr int kSpeed = 115'200;  // bits per second
constexpr int kBufferSize = 1024;

head_core::Receiver receiver;

}  // namespace

void start() {
  const uart_config_t config = {.baud_rate = kSpeed,
                                .data_bits = UART_DATA_8_BITS,
                                .parity = UART_PARITY_DISABLE,
                                .stop_bits = UART_STOP_BITS_1,
                                .flow_ctrl = UART_HW_FLOWCTRL_DISABLE};
  ESP_ERROR_CHECK(uart_driver_install(board::kLinkPort, kBufferSize, kBufferSize, 0, nullptr, 0));
  ESP_ERROR_CHECK(uart_param_config(board::kLinkPort, &config));
  ESP_ERROR_CHECK(uart_set_pin(board::kLinkPort, board::kLinkTransmit, board::kLinkReceive,
                               UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
}

std::optional<head_core::FaceMessage> receive() {
  std::optional<head_core::FaceMessage> last;
  std::array<std::uint8_t, 128> bytes{};
  int count = 0;
  while ((count = uart_read_bytes(board::kLinkPort, bytes.data(), bytes.size(), 0)) > 0) {
    for (const std::uint8_t byte : std::span(bytes).first(static_cast<std::size_t>(count))) {
      if (const auto message = receiver.receive(byte)) {
        last = message;
      }
    }
  }
  return last;
}

void send(const head_core::Status& status) {
  const head_core::EncodedFrame frame = head_core::encode_status(status);
  uart_write_bytes(board::kLinkPort, frame.bytes.data(), frame.size);
}

std::uint16_t rejected_frames() { return receiver.rejected_frames(); }

}  // namespace link
