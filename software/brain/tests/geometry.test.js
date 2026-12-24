import { expect, test } from "vitest";

import { pointerDirection, turn } from "../src/openmiaou/simulator/web/geometry.js";

test("a straight head leaves points in place", () => {
  expect(turn({ x: 10, y: 20, z: 30 }, { yaw: 0, pitch: 0 })).toEqual({ x: 10, y: 20, z: 30 });
});

test("the robot's left is on the right of the picture", () => {
  expect(turn({ x: 0, y: 0, z: 1 }, { yaw: 30, pitch: 0 }).x).toBeCloseTo(0.5);
  expect(pointerDirection(1, 0.45).yaw).toBeGreaterThan(0);
});

test("a raised head moves the nose upwards", () => {
  expect(turn({ x: 0, y: 0, z: 1 }, { yaw: 0, pitch: 30 }).y).toBeCloseTo(0.5);
  expect(pointerDirection(0.5, 0).pitch).toBeGreaterThan(0);
});
