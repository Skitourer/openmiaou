idf_component_register(
  SRCS app_main.cpp ears.cpp link.cpp screens.cpp touch_pad.cpp
  INCLUDE_DIRS .
  REQUIRES head_core esp_driver_gpio esp_driver_ledc esp_driver_spi esp_driver_touch_sens
           esp_driver_uart esp_lcd esp_timer)
target_compile_options(${COMPONENT_LIB} PRIVATE -Wall -Wextra -Werror
                       # Fields left out of ESP-IDF structures are zero, their documented default.
                       -Wno-missing-field-initializers)
