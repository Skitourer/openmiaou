import { expect, test } from "vitest";

import { EYE_SIZE, toImage } from "../src/openmiaou/simulator/web/eye-picture.js";

test("pixels keep their colours", () => {
  const bytes = new Uint8Array(EYE_SIZE * EYE_SIZE * 2);
  bytes.set([0x00, 0xf8, 0xe0, 0x07, 0x1f, 0x00]);
  const pixels = toImage(bytes);
  expect([...pixels.slice(0, 12)]).toEqual([255, 0, 0, 255, 0, 255, 0, 255, 0, 0, 255, 255]);
});
