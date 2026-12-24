# Messages between the Raspberry Pi and the head board

Serial link at 115,200 bits per second, 8 data bits, no parity, 1 stop bit, on the 4-wire head cable ([wiring](wiring.md)). Written twice, in `software/brain/src/openmiaou/head_link.py` and `software/head-board/components/head_core/src/protocol.cpp`. The same example messages are tested on both sides.

## Frame

1. The message, numbers with their low byte first.
2. Its CRC-16/CCITT-FALSE, low byte first.
3. Both are encoded with COBS (Consistent Overhead Byte Stuffing), which removes every zero.
4. One zero marks the end.

A damaged message is ignored, and the next zero is enough to start again. The boot messages of the ESP32-S3, sent on the same wire, are ignored in the same way.

## Face, from the Pi to the head

18 bytes once encoded, sent 30 times per second.

| Byte | Content | Unit |
| --- | --- | --- |
| 0 | Type, `0x01` | |
| 1 | Sequence number, from 0 to 255 then 0 again | |
| 2, 3 | Eyes, left and right. Positive towards the robot's left | 0.01°, signed |
| 4, 5 | Eyes, up and down. Positive upwards | 0.01°, signed |
| 6 | Upper lid opening | 1/255 |
| 7 | Lower lid opening | 1/255 |
| 8 | Pupil size | 1/255 |
| 9, 10 | Left ear, positive outwards | 0.01°, signed |
| 11, 12 | Right ear, positive outwards | 0.01°, signed |
| 13 | Bit 0: the camera or the microphone may be working | |

## Status, from the head to the Pi

9 bytes once encoded, sent about 17 times per second.

| Byte | Content |
| --- | --- |
| 0 | Type, `0x81` |
| 1 | Sequence number of the last face received |
| 2 | Bit 0: head petted. Bit 1: link lost |
| 3, 4 | Messages refused since start-up, 65,535 at most |

A message whose meaning changes takes a new type number, so that an old program refuses it.
