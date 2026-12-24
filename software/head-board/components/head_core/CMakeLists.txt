# Portable part of the head program: compiled for the board and for the tests on a computer.
set(HEAD_CORE_SOURCES src/eye.cpp src/face_guard.cpp src/protocol.cpp src/touch.cpp)

if(ESP_PLATFORM)
  idf_component_register(SRCS ${HEAD_CORE_SOURCES} INCLUDE_DIRS include)
  target_compile_options(${COMPONENT_LIB} PRIVATE -Wall -Wextra -Werror -O2)
else()
  add_library(head_core STATIC ${HEAD_CORE_SOURCES})
  target_include_directories(head_core PUBLIC include)
  target_compile_features(head_core PUBLIC cxx_std_20)
endif()
