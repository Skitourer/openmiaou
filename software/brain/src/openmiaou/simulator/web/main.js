/** Page of the simulator: sends what the person does, shows what the head does. */

import { drawHead } from "./drawing.js";
import { EYE_SIZE, toImage } from "./eye-picture.js";
import { pointerDirection } from "./geometry.js";
import { Webcam } from "./webcam.js";

/** @typedef {import("./drawing.js").HeadState} HeadState */

/** The server forgets a person after 3 seconds without news. */
const REFRESH_PERIOD = 1000;

/**
 * @type {{
 *   language: string, texts: Record<string, string>, recorded: string[], head_board: boolean
 * }}
 */
const {
  language,
  texts,
  recorded,
  head_board: headBoard,
} = await (await fetch("/texts.json")).json();

/** @type {{ person: import("./geometry.js").Direction | null, petted: boolean }} */
const lasting = { person: null, petted: false };
/** @type {HeadState | null} */
let latest = null;
let soundOn = false;
let lastUtterance = 0;

/**
 * @template {HTMLElement} T
 * @param {string} id
 * @param {new () => T} type
 * @returns {T}
 */
function element(id, type) {
  const found = document.getElementById(id);
  if (!(found instanceof type)) {
    throw new Error(`missing element: ${id}`);
  }
  return found;
}

/** @param {string} id */
function text(id) {
  return texts[id] ?? id;
}

/** @param {Record<string, unknown>} [event] */
async function send(event = {}) {
  await fetch("/stimulus", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ...lasting, ...event }),
  });
}

/** @param {HeadState["utterance"]} utterance */
function play(utterance) {
  if (!soundOn) {
    return;
  }
  const { sound, phrase } = utterance;
  if (sound) {
    const audio = new Audio(`/sounds/${sound}.wav`);
    audio.addEventListener("ended", () => speak(phrase));
    void audio.play();
  } else {
    speak(phrase);
  }
}

/** @param {string | null} phrase */
function speak(phrase) {
  if (!phrase) {
    return;
  }
  if (recorded.includes(phrase)) {
    void new Audio(`/phrases/${phrase}.wav`).play();
    return;
  }
  // Only a voice installed on this computer: the others send the text to the internet.
  const voice = speechSynthesis
    .getVoices()
    .find((candidate) => candidate.localService && candidate.lang.startsWith(language));
  if (voice) {
    const speech = new SpeechSynthesisUtterance(text(phrase));
    speech.voice = voice;
    speech.lang = voice.lang;
    speechSynthesis.speak(speech);
  }
}

const scene = element("scene", HTMLCanvasElement);
const status = element("status", HTMLParagraphElement);
const phraseLine = element("phrase", HTMLParagraphElement);
const petButton = element("pet", HTMLButtonElement);
const sleepButton = element("sleep", HTMLButtonElement);
const guestButton = element("guest", HTMLButtonElement);
const soundButton = element("sound", HTMLButtonElement);
const webcamButton = element("webcam", HTMLButtonElement);
const webcamView = element("webcam-view", HTMLCanvasElement);
const webcamMessage = element("webcam-message", HTMLParagraphElement);
const webcam = new Webcam(webcamView, showWebcam);

/** @param {boolean} on */
function showWebcam(on) {
  webcamView.hidden = !on;
  setText(webcamMessage, on ? text("page.webcam_private") : "");
  setText(webcamButton, text(on ? "page.webcam_off" : "page.webcam_on"));
}

/** @param {HeadState} state */
function showState(state) {
  latest = state;
  // Requirements D5 and D8: the webcam is really released, and only a click starts it again.
  if (!state.recording_indicator) {
    webcam.stop();
  }
  webcamButton.disabled = !state.recording_indicator;
  const recording = state.recording_indicator ? "page.recording" : "page.not_recording";
  setText(status, `${text(`emotion.${state.emotion}`)} · ${text(recording)}`);
  setText(sleepButton, text(state.mode.asleep ? "page.wake" : "page.sleep"));
  setText(guestButton, text(state.mode.guest ? "page.guest_off" : "page.guest_on"));
  if (state.utterance.number !== lastUtterance) {
    lastUtterance = state.utterance.number;
    const { sound, phrase } = state.utterance;
    const parts = [sound && text(`sound.${sound}`), phrase && text(phrase)];
    setText(phraseLine, parts.filter(Boolean).join(" · "));
    play(state.utterance);
  }
}

/**
 * @param {HTMLElement} target
 * @param {string} value
 */
function setText(target, value) {
  // Unchanged text is left alone, so that screen readers do not repeat it.
  if (target.textContent !== value) {
    target.textContent = value;
  }
}

function drawLatest() {
  const context = scene.getContext("2d");
  if (context && latest) {
    drawHead(context, latest, headBoard ? eyePicture : null);
  }
  requestAnimationFrame(drawLatest);
}

/** Picture of an eye drawn by the program of the head board. */
const eyePicture = new OffscreenCanvas(EYE_SIZE, EYE_SIZE);

async function refreshEyePicture() {
  const response = await fetch("/eye");
  if (response.ok) {
    const pixels = toImage(new Uint8Array(await response.arrayBuffer()));
    const image = new ImageData(pixels, EYE_SIZE, EYE_SIZE);
    eyePicture.getContext("2d")?.putImageData(image, 0, 0);
  }
  requestAnimationFrame(() => void refreshEyePicture());
}

/** @param {boolean} petted */
function setPetted(petted) {
  if (lasting.petted !== petted) {
    lasting.petted = petted;
    void send();
  }
}

document.documentElement.lang = language;
document.title = text("page.title");
scene.setAttribute("aria-label", text("page.scene"));
webcamView.setAttribute("aria-label", text("page.webcam_view"));
for (const node of document.querySelectorAll("[data-text]")) {
  node.textContent = text(node.getAttribute("data-text") ?? "");
}

scene.addEventListener("pointermove", (event) => {
  const box = scene.getBoundingClientRect();
  lasting.person = pointerDirection(
    (event.clientX - box.left) / box.width,
    (event.clientY - box.top) / box.height,
  );
  void send();
});
scene.addEventListener("pointerleave", () => {
  lasting.person = null;
  void send();
});
petButton.addEventListener("pointerdown", () => setPetted(true));
for (const name of ["pointerup", "pointerleave", "pointercancel", "keyup", "blur"]) {
  petButton.addEventListener(name, () => setPetted(false));
}
petButton.addEventListener("keydown", (event) => {
  if (event.key === " " || event.key === "Enter") {
    setPetted(true);
  }
});
element("noise", HTMLButtonElement).addEventListener("click", () => send({ loud_noise: true }));
element("talk", HTMLButtonElement).addEventListener("click", () => send({ spoken_to: true }));
sleepButton.addEventListener("click", () =>
  send({ command: latest?.mode.asleep ? "wake" : "sleep" }),
);
guestButton.addEventListener("click", () =>
  send({ command: latest?.mode.guest ? "guest_off" : "guest_on" }),
);
webcamButton.addEventListener("click", async () => {
  if (webcam.on) {
    webcam.stop();
    return;
  }
  try {
    await webcam.start();
  } catch {
    setText(webcamMessage, text("page.webcam_refused"));
  }
});
soundButton.addEventListener("click", () => {
  soundOn = true;
  soundButton.hidden = true;
});
setInterval(() => {
  if (lasting.person || lasting.petted) {
    void send();
  }
}, REFRESH_PERIOD);

const states = new EventSource("/states");
states.addEventListener("message", (event) => showState(JSON.parse(event.data)));
states.addEventListener("error", () => setText(status, text("page.disconnected")));
requestAnimationFrame(drawLatest);
if (headBoard) {
  void refreshEyePicture();
}
