/// Wiring of the head board, from hardware/electronics/head and the pinout of the XIAO.
#pragma once

#include "driver/gpio.h"
#include "driver/spi_master.h"
#include "driver/uart.h"

namespace board {

inline constexpr int kTouchChannel = 1;                   // D0, GPIO1
inline constexpr gpio_num_t kEarLeft = GPIO_NUM_2;        // D1, connector J3 (SERVO_G)
inline constexpr gpio_num_t kEarRight = GPIO_NUM_3;       // D2, connector J4 (SERVO_D)
inline constexpr gpio_num_t kScreenData = GPIO_NUM_4;     // D3, DC of both screens
inline constexpr gpio_num_t kScreenLeft = GPIO_NUM_5;     // D4, connector J1 (CS_G)
inline constexpr gpio_num_t kScreenRight = GPIO_NUM_6;    // D5, connector J2 (CS_D)
inline constexpr gpio_num_t kLinkTransmit = GPIO_NUM_43;  // D6
inline constexpr gpio_num_t kLinkReceive = GPIO_NUM_44;   // D7
inline constexpr gpio_num_t kScreenClock = GPIO_NUM_7;    // D8
inline constexpr gpio_num_t kBacklight = GPIO_NUM_8;      // D9
inline constexpr gpio_num_t kScreenMosi = GPIO_NUM_9;     // D10

inline constexpr spi_host_device_t kScreenBus = SPI2_HOST;
inline constexpr uart_port_t kLinkPort = UART_NUM_1;

}  // namespace board
