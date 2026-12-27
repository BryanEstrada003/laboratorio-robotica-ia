// Cámara y detectores. El video nunca sale de esta página.
const VERSION = "https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@1.5.0";
let biblioteca;

async function cargar() {
  biblioteca ??= (async () => {
    const m = await import(`${VERSION}/vision_bundle.mjs`);
    return { m, archivos: await m.FilesetResolver.forVisionTasks(`${VERSION}/wasm`) };
  })().catch((e) => {
    biblioteca = undefined;
    throw e;
  });
  return biblioteca;
}

const modelo = (nombre) => new URL(`../modelos/${nombre}`, import.meta.url).href;

export async function crearDetectorCara() {
  const { m, archivos } = await cargar();
  return m.FaceDetector.createFromOptions(archivos, {
    baseOptions: { modelAssetPath: modelo("blaze_face_short_range.tflite") },
    runningMode: "VIDEO", minDetectionConfidence: 0.6,
  });
}

export async function crearDetectorManos() {
  const { m, archivos } = await cargar();
  return m.HandLandmarker.createFromOptions(archivos, {
    baseOptions: { modelAssetPath: modelo("hand_landmarker.task") },
    runningMode: "VIDEO", numHands: 1,
  });
}

/** Conecta los botones de encender/apagar, el video y un ciclo por cada imagen. */
export function prepararCamara({ boton, video, lienzo, estado, crearDetector, alVer, alApagar }) {
  let flujo = null;
  let detector = null;
  let turno = 0;

  function apagar(mensaje = "Cámara apagada.") {
    turno++;
    flujo?.getTracks().forEach((t) => t.stop());
    flujo = null;
    video.srcObject = null;
    lienzo.getContext("2d").clearRect(0, 0, lienzo.width, lienzo.height);
    lienzo.parentElement.classList.remove("encendida");
    boton.textContent = "Encender cámara";
    estado.textContent = mensaje;
    alApagar?.();
  }

  async function encender() {
    boton.disabled = true;
    try {
      estado.textContent = "Pidiendo permiso para usar la cámara…";
      flujo = await navigator.mediaDevices.getUserMedia({
        video: { width: { ideal: 640 }, height: { ideal: 480 }, facingMode: "user" }, audio: false,
      });
      flujo.getVideoTracks()[0].addEventListener("ended", () => apagar("La cámara se desconectó."));
      video.srcObject = flujo;
      await video.play();
      estado.textContent = "Cargando la IA. La primera vez puede tardar…";
      detector ??= await crearDetector();
    } catch (error) {
      const mensajes = {
        NotAllowedError: "No diste permiso para la cámara. Puedes cambiarlo en el candado de la barra de direcciones.",
        NotFoundError: "No encuentro ninguna cámara.",
        NotReadableError: "Otra aplicación está usando la cámara.",
      };
      console.error(error);
      apagar(mensajes[error.name] ?? "No se pudo cargar la IA. Revisa tu conexión e inténtalo otra vez.");
      return;
    } finally {
      boton.disabled = false;
    }
    lienzo.width = video.videoWidth;
    lienzo.height = video.videoHeight;
    lienzo.parentElement.classList.add("encendida");
    boton.textContent = "Apagar cámara";
    estado.textContent = "Cámara encendida. El video no sale de tu equipo.";
    const mio = ++turno;
    let anterior = -1;
    const ciclo = () => {
      if (mio !== turno) return;
      if (video.currentTime !== anterior && video.readyState >= 2) {
        anterior = video.currentTime;
        const dibujo = lienzo.getContext("2d");
        dibujo.clearRect(0, 0, lienzo.width, lienzo.height);
        alVer(detector.detectForVideo(video, performance.now()), dibujo, lienzo);
      }
      requestAnimationFrame(ciclo);
    };
    ciclo();
  }

  boton.addEventListener("click", () => (flujo ? apagar() : encender()));
  addEventListener("pagehide", () => flujo && apagar());
}
