# Third-party material

- **KiCad libraries**: the boards use symbols and footprints from the KiCad libraries
  (CC-BY-SA 4.0). The [KiCad exception](https://www.kicad.org/libraries/license/) waives
  their share-alike and attribution conditions for designs that use them.
- **Reference designs**: the charger board follows the application circuit of the Texas
  Instruments BQ25798 and its TIDA-050047 reference design. Some choices follow published
  Waveshare schematics. No file from these companies is included.
- **Dimensions**: modelled components (Raspberry Pi, servos, motors, modules) are simplified
  shapes drawn from manufacturer dimensions. Names and trademarks belong to their owners;
  no affiliation is implied.
- **Standards**: safety documents cite EN, IEC and IPC standards without reproducing them.
- **Robot's voice**: the recorded phrases in `software/brain/src/openmiaou/recordings` were made
  with the "siwis" voice of [Piper](https://huggingface.co/rhasspy/piper-voices), then raised in
  pitch. The voice comes from the
  [SIWIS corpus](https://datashare.is.ed.ac.uk/handle/10283/2353) (CC BY 4.0). Neither Piper
  (GPL-3.0) nor the voice model is included.
- **Face detection model**: `software/brain/src/openmiaou/models` contains the unmodified YuNet model
  from the [OpenCV Zoo](https://huggingface.co/opencv/face_detection_yunet) (MIT, copyright 2020
  Shiqi Yu, licence next to the model).
- **OpenCV** (Apache-2.0) and **NumPy** (BSD-3-Clause) are installed with the head software and are
  not included.
- **ESP-IDF** and the **esp_lcd_gc9a01** driver (Apache-2.0, Espressif) are downloaded when the head
  board program is built and are not included.
- **three.js** (MIT) is downloaded by the video tool and is not included.
