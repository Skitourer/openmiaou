/** Webcam of this computer: its pictures only go to the simulator, on this same computer. */

/** Same size as CAMERA in webcam.py. */
export const WIDTH = 640;
export const HEIGHT = 360;
const PERIOD = 100;

/** @typedef {{ x: number, y: number, width: number }} Face */

/**
 * Largest part of a picture that has the shape of the robot's camera, taken in the middle.
 *
 * @param {number} width
 * @param {number} height
 */
export function centralPart(width, height) {
  const scale = Math.min(width / WIDTH, height / HEIGHT);
  const part = { width: WIDTH * scale, height: HEIGHT * scale };
  return { x: (width - part.width) / 2, y: (height - part.height) / 2, ...part };
}

/** Sends the pictures and shows them with the faces found. */
export class Webcam {
  /** @type {MediaStream | null} */
  #stream = null;
  #video = document.createElement("video");
  #picture = new OffscreenCanvas(WIDTH, HEIGHT);
  #view;
  #onChange;
  /** Changes at each start and stop, so that an older start or loop knows it is over. */
  #turn = 0;

  /**
   * @param {HTMLCanvasElement} view
   * @param {(on: boolean) => void} onChange
   */
  constructor(view, onChange) {
    this.#view = view;
    this.#onChange = onChange;
    this.#video.muted = true;
    this.#video.playsInline = true;
  }

  get on() {
    return this.#stream !== null;
  }

  async start() {
    this.stop();
    const turn = this.#turn;
    const stream = await navigator.mediaDevices.getUserMedia({
      video: { width: { ideal: 1280 }, height: { ideal: 720 } },
      audio: false,
    });
    if (turn !== this.#turn) {
      release(stream);
      return;
    }
    this.#stream = stream;
    this.#video.srcObject = stream;
    // The webcam was unplugged, or the permission was taken back.
    stream.getVideoTracks()[0]?.addEventListener("ended", () => this.stop());
    this.#onChange(true);
    await this.#video.play();
    void this.#run(turn);
  }

  stop() {
    this.#turn += 1;
    if (this.#stream) {
      release(this.#stream);
      this.#stream = null;
      this.#video.srcObject = null;
      this.#view.getContext("2d")?.clearRect(0, 0, WIDTH, HEIGHT);
      this.#onChange(false);
    }
  }

  /** @param {number} turn */
  async #run(turn) {
    while (turn === this.#turn) {
      const pause = new Promise((resolve) => setTimeout(resolve, PERIOD));
      try {
        await this.#sendPicture(turn);
      } catch {
        this.stop(); // The simulator is stopped: the webcam must not stay on for nothing.
      }
      await pause;
    }
  }

  /** @param {number} turn */
  async #sendPicture(turn) {
    const context = this.#picture.getContext("2d", { willReadFrequently: true });
    if (!context || !this.#video.videoWidth) {
      return;
    }
    const { x, y, width, height } = centralPart(this.#video.videoWidth, this.#video.videoHeight);
    context.drawImage(this.#video, x, y, width, height, 0, 0, WIDTH, HEIGHT);
    const response = await fetch("/picture", {
      method: "POST",
      headers: { "Content-Type": "application/octet-stream" },
      body: context.getImageData(0, 0, WIDTH, HEIGHT).data,
    });
    if (response.ok) {
      const faces = await response.json();
      if (turn === this.#turn) {
        this.#show(faces);
      }
    }
  }

  /** @param {Face[]} faces */
  #show(faces) {
    const context = this.#view.getContext("2d");
    if (!context) {
      return;
    }
    context.save();
    // Like a mirror, which is what people expect when they see themselves.
    context.translate(WIDTH, 0);
    context.scale(-1, 1);
    context.drawImage(this.#picture, 0, 0);
    context.strokeStyle = "#ff9f1c";
    context.lineWidth = 6;
    for (const face of faces) {
      context.beginPath();
      context.arc(face.x, face.y, face.width * 0.75, 0, 2 * Math.PI);
      context.stroke();
    }
    context.restore();
  }
}

/** @param {MediaStream} stream */
function release(stream) {
  for (const track of stream.getTracks()) {
    track.stop();
  }
}
