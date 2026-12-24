/** Pure geometry of the picture: no drawing and no page here. */

const RADIANS = Math.PI / 180;

/** Widest directions a pointer can show, in degrees. */
const VIEW_YAW = 80;
const VIEW_PITCH = 40;

/** @typedef {{ yaw: number, pitch: number }} Direction */

/**
 * Place a point of the head, seen from the front, once the neck has turned.
 *
 * The viewer faces the robot, so the robot's left is on the right of the picture.
 *
 * @param {{ x: number, y: number, z: number }} point x to the right, y upwards, z to the viewer
 * @param {Direction} neck
 * @returns {{ x: number, y: number, z: number }}
 */
export function turn(point, neck) {
  const yaw = neck.yaw * RADIANS;
  const pitch = neck.pitch * RADIANS;
  const y = point.y * Math.cos(pitch) + point.z * Math.sin(pitch);
  const depth = point.z * Math.cos(pitch) - point.y * Math.sin(pitch);
  return {
    x: point.x * Math.cos(yaw) + depth * Math.sin(yaw),
    y,
    z: depth * Math.cos(yaw) - point.x * Math.sin(yaw),
  };
}

/**
 * Turn a position in the picture, from 0 to 1, into the direction of a person.
 *
 * @param {number} across 0 on the left, 1 on the right
 * @param {number} down 0 at the top, 1 at the bottom
 * @returns {Direction}
 */
export function pointerDirection(across, down) {
  return { yaw: (across * 2 - 1) * VIEW_YAW, pitch: (0.45 - down) * 2 * VIEW_PITCH };
}
