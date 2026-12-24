# Tests and preview of the head program on a computer, without the board.
cmake_minimum_required(VERSION 3.25)
project(head_board_host LANGUAGES CXX)

set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
option(HEAD_SANITIZERS "Stop on memory errors and undefined behaviour" OFF)

if(MSVC)
  add_compile_options(/W4 /WX)
else()
  add_compile_options(-Wall -Wextra -Wconversion -Werror)
endif()
if(HEAD_SANITIZERS)
  add_compile_options(-fsanitize=address,undefined -fno-sanitize-recover=all)
  add_link_options(-fsanitize=address,undefined)
endif()

add_subdirectory(../components/head_core head_core)

add_executable(head_preview preview.cpp)
target_link_libraries(head_preview PRIVATE head_core)

include(FetchContent)
FetchContent_Declare(
  GTest
  URL https://github.com/google/googletest/archive/refs/tags/v1.17.0.zip
  FIND_PACKAGE_ARGS)
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(GTest)

enable_testing()
include(GoogleTest)
add_executable(head_tests tests/eye_test.cpp tests/face_guard_test.cpp tests/protocol_test.cpp
                          tests/touch_test.cpp)
target_link_libraries(head_tests PRIVATE head_core GTest::gtest_main)
gtest_discover_tests(head_tests)
