/// Serial link with the Raspberry Pi.
#pragma once

#include <optional>

#include "head_core/protocol.hpp"

namespace link {

void start();

/// Read everything that has arrived and return the last valid message, if any.
std::optional<head_core::FaceMessage> receive();

void send(const head_core::Status& status);

std::uint16_t rejected_frames();

}  // namespace link
