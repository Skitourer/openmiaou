import { expect, test } from "vitest";
import { centralPart } from "../src/openmiaou/simulator/web/webcam.js";

test("a picture of the same shape is used whole", () => {
  expect(centralPart(1280, 720)).toEqual({ x: 0, y: 0, width: 1280, height: 720 });
});

test("the top and bottom of a squarer picture are left out", () => {
  expect(centralPart(640, 480)).toEqual({ x: 0, y: 60, width: 640, height: 360 });
});
