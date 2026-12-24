/// The two round screens (GC9A01) that show the eyes.
#pragma once

#include "head_core/face.hpp"

namespace screens {

void start();

/// Draw both eyes, unless nothing visible has changed since the last call.
void show(const head_core::Face& face);

}  // namespace screens
