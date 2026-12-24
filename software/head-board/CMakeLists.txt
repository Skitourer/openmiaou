# Program of the head board (Seeed XIAO ESP32-S3 Plus), built with ESP-IDF.
cmake_minimum_required(VERSION 3.22)
include($ENV{IDF_PATH}/tools/cmake/project.cmake)
idf_build_set_property(MINIMAL_BUILD ON)
project(openmiaou_head_board)
