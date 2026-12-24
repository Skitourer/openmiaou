/** Pictures drawn by the program of the head board. */

/** Width and height in pixels, as in software/head-board. */
export const EYE_SIZE = 240;

/**
 * Convert RGB565 pixels, low byte first, into the format of a canvas.
 *
 * @param {Uint8Array} bytes
 * @returns {Uint8ClampedArray<ArrayBuffer>}
 */
export function toImage(bytes) {
  const pixels = new Uint8ClampedArray(EYE_SIZE * EYE_SIZE * 4);
  for (let index = 0; index < EYE_SIZE * EYE_SIZE; index += 1) {
    const value = (bytes[2 * index] ?? 0) | ((bytes[2 * index + 1] ?? 0) << 8);
    pixels[4 * index] = ((value >> 11) * 255) / 31;
    pixels[4 * index + 1] = (((value >> 5) & 63) * 255) / 63;
    pixels[4 * index + 2] = ((value & 31) * 255) / 31;
    pixels[4 * index + 3] = 255;
  }
  return pixels;
}
