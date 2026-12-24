/// Copper pad under the top of the head.
#pragma once

namespace touch_pad {

void start();

/// Tell whether someone is petting the head. Call it at a regular pace.
bool is_touched();

}  // namespace touch_pad
