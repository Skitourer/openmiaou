/** Draw the simulated head on a canvas. */

import { turn } from "./geometry.js";

/**
 * @typedef {import("./geometry.js").Direction} Direction
 * @typedef {{
 *   emotion: string,
 *   expression: {
 *     upper_lid: number, lower_lid: number, pupil: number, ear_left: number, ear_right: number
 *   },
 *   gaze: { neck: Direction, eyes: Direction },
 *   mode: { asleep: boolean, guest: boolean },
 *   recording_indicator: boolean,
 *   utterance: { number: number, sound: string | null, phrase: string | null },
 * }} HeadState
 */

const SHELL = "#eceae4";
const SHADE = "#c9c6bd";
const DARK = "#4b4f5a";
const IRIS = "#2fb3a8";
const RED = "#c9302f";
const EYE_RADIUS = 58;
const HEAD_CENTER = { x: 480, y: 290 };

/**
 * @param {CanvasRenderingContext2D} context
 * @param {HeadState} state
 * @param {CanvasImageSource | null} eyePicture eye drawn by the head board, or null to draw it here
 */
export function drawHead(context, state, eyePicture) {
  const { neck, eyes } = state.gaze;
  context.fillStyle = "#dfe8ea";
  context.fillRect(0, 0, context.canvas.width, context.canvas.height);
  drawStand(context);
  drawEar(context, neck, -1, state.expression.ear_right);
  drawEar(context, neck, 1, state.expression.ear_left);
  ellipse(context, HEAD_CENTER.x, HEAD_CENTER.y, 215, 155, SHELL, SHADE);
  for (const side of [-1, 1]) {
    drawEye(context, neck, eyes, side, state, eyePicture);
  }
  drawMuzzle(context, neck);
}

/** @param {CanvasRenderingContext2D} context */
function drawStand(context) {
  ellipse(context, 480, 452, 70, 40, DARK);
  context.beginPath();
  context.moveTo(370, 470);
  context.bezierCurveTo(300, 540, 280, 640, 285, 700);
  context.lineTo(675, 700);
  context.bezierCurveTo(680, 640, 660, 540, 590, 470);
  context.closePath();
  fillAndStroke(context, SHELL, SHADE);
  for (let row = -2; row <= 2; row += 1) {
    for (let column = -2; column <= 2; column += 1) {
      if (Math.abs(row) + Math.abs(column) < 4) {
        ellipse(context, 480 + column * 14, 600 + row * 14, 4, 4, DARK);
      }
    }
  }
}

/**
 * @param {CanvasRenderingContext2D} context
 * @param {Direction} neck
 * @param {number} side -1 on the left of the picture, 1 on the right
 * @param {number} angle degrees, positive outwards
 */
function drawEar(context, neck, side, angle) {
  const base = place(neck, side * 125, 115, -20);
  const width = 58 * Math.cos((angle + 15 + side * neck.yaw) * (Math.PI / 180));
  context.save();
  context.translate(base.x, base.y);
  // The ear post leans outwards by about 25 degrees on the 3D model.
  context.rotate(side * 0.43);
  triangle(context, width, 125, 10);
  fillAndStroke(context, SHELL, SHADE);
  // Seen from behind, an ear shows no red.
  if (width > 0) {
    triangle(context, width * 0.62, 88, -8);
    context.fillStyle = RED;
    context.fill();
  }
  context.restore();
}

/**
 * @param {CanvasRenderingContext2D} context
 * @param {Direction} neck
 * @param {Direction} eyes
 * @param {number} side
 * @param {HeadState} state
 * @param {CanvasImageSource | null} eyePicture
 */
function drawEye(context, neck, eyes, side, state, eyePicture) {
  const center = place(neck, side * 92, 18, 140);
  if (center.z < 0) {
    return;
  }
  const squeeze = Math.max(0.3, Math.cos(neck.yaw * (Math.PI / 180)));
  context.save();
  context.translate(center.x, center.y);
  context.scale(squeeze, 1);
  ellipse(context, 0, 0, EYE_RADIUS + 14, EYE_RADIUS + 14, SHELL, SHADE);
  context.beginPath();
  context.arc(0, 0, EYE_RADIUS, 0, Math.PI * 2);
  context.clip();
  if (eyePicture) {
    context.drawImage(eyePicture, -EYE_RADIUS, -EYE_RADIUS, EYE_RADIUS * 2, EYE_RADIUS * 2);
  } else {
    drawEyeContent(context, eyes, state);
  }
  context.restore();
}

/**
 * Same picture as software/head-board/components/head_core/src/eye.cpp: change both together.
 *
 * @param {CanvasRenderingContext2D} context
 * @param {Direction} eyes
 * @param {HeadState} state
 */
function drawEyeContent(context, eyes, state) {
  const { upper_lid: upper, lower_lid: lower, pupil } = state.expression;
  context.fillStyle = "#14171c";
  context.fillRect(-EYE_RADIUS, -EYE_RADIUS, EYE_RADIUS * 2, EYE_RADIUS * 2);
  const x = eyes.yaw * 0.9;
  const y = -eyes.pitch * 0.9;
  ellipse(context, x, y, 48, 48, IRIS);
  ellipse(context, x, y, 8 + 26 * pupil, 38, "#14171c");
  ellipse(context, x + 14, y - 18, 9, 9, "#ffffff");
  // Lids cover the round screen from the top and from the bottom.
  context.fillStyle = SHADE;
  const top = -EYE_RADIUS + 2 * EYE_RADIUS * (1 - upper);
  context.fillRect(-EYE_RADIUS, -EYE_RADIUS, EYE_RADIUS * 2, top + EYE_RADIUS);
  const bottom = EYE_RADIUS - 2 * EYE_RADIUS * (1 - lower);
  context.beginPath();
  context.moveTo(-EYE_RADIUS, EYE_RADIUS + 1);
  context.lineTo(-EYE_RADIUS, bottom + 14 * (1 - lower));
  context.quadraticCurveTo(0, bottom - 22 * (1 - lower), EYE_RADIUS, bottom + 14 * (1 - lower));
  context.lineTo(EYE_RADIUS, EYE_RADIUS + 1);
  context.fill();
  if (upper < 0.03) {
    context.beginPath();
    context.arc(0, -20, 44, Math.PI * 0.2, Math.PI * 0.8);
    context.lineWidth = 6;
    context.strokeStyle = DARK;
    context.stroke();
  }
  // Requirement D5: this dot stays above the lids, so a blink never hides it.
  if (state.recording_indicator) {
    ellipse(context, 0, -47, 7, 7, "#ff9f1c", "#14171c");
  }
}

/**
 * @param {CanvasRenderingContext2D} context
 * @param {Direction} neck
 */
function drawMuzzle(context, neck) {
  const nose = place(neck, 0, -55, 175);
  ellipse(context, nose.x, nose.y + 8, 50, 38, SHELL, SHADE);
  ellipse(context, nose.x, nose.y, 19, 19, RED);
  ellipse(context, nose.x, nose.y, 10, 10, "#14171c");
}

/**
 * @param {Direction} neck
 * @param {number} x
 * @param {number} y
 * @param {number} z
 */
function place(neck, x, y, z) {
  const point = turn({ x, y, z }, neck);
  return { x: HEAD_CENTER.x + point.x, y: HEAD_CENTER.y - point.y, z: point.z };
}

/**
 * @param {CanvasRenderingContext2D} context
 * @param {number} halfWidth
 * @param {number} height
 * @param {number} bottom
 */
function triangle(context, halfWidth, height, bottom) {
  context.beginPath();
  context.moveTo(-halfWidth, bottom);
  context.lineTo(0, -height);
  context.lineTo(halfWidth, bottom);
  context.closePath();
}

/**
 * @param {CanvasRenderingContext2D} context
 * @param {number} x
 * @param {number} y
 * @param {number} radiusX
 * @param {number} radiusY
 * @param {string} fill
 * @param {string} [stroke]
 */
function ellipse(context, x, y, radiusX, radiusY, fill, stroke) {
  context.beginPath();
  context.ellipse(x, y, radiusX, radiusY, 0, 0, Math.PI * 2);
  fillAndStroke(context, fill, stroke);
}

/**
 * @param {CanvasRenderingContext2D} context
 * @param {string} fill
 * @param {string} [stroke]
 */
function fillAndStroke(context, fill, stroke) {
  context.fillStyle = fill;
  context.fill();
  if (stroke) {
    context.lineJoin = "round";
    context.lineWidth = 4;
    context.strokeStyle = stroke;
    context.stroke();
  }
}
