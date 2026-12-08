/**
 * Configuración pública del sitio.
 *
 * Publicación: ver DEPLOY-FIREBASE.md (firebase.json ya está en el repo).
 *
 * EmailJS (dashboard):
 * 1. Allowed Origins: cada URL del sitio (ej. https://prestart-app.web.app,
 *    https://arthyllery.github.io, https://app.pre-start.workers.dev)
 * 2. En la plantilla → Settings → Enable reCAPTCHA V2
 * 3. Pega ahí el Secret Key de reCAPTCHA (nunca en este archivo)
 *
 * Releases: la web pregunta a GitHub el último release del repo.
 * Tip: sube el APK siempre como "app-release.apk" (o deja que el script
 * elija el primer .apk del release). Opcional: adjunta un archivo
 * "app-release.apk.sha256" con el hash para mostrarlo en la página.
 */
window.PRESTART_CONFIG = {
  site: {
    /** URL pública principal; debe coincidir con og:canonical en index.html si es tu dominio principal */
    url: "https://getprestart.web.app"
  },
  /** Google Tag Manager; GA4 se configura dentro del contenedor en tagmanager.google.com */
  gtm: {
    containerId: "GTM-KVP7T5ZB"
  },
  emailjs: {
    publicKey: "Mo5mdNAPA2z3udcOv",
    serviceId: "service_m13t7ci",
    templateId: "template_hnhgtmi"
  },
  recaptchaSiteKey: "6LdjTXstAAAAAHzATEgwG1Jrgfy1ndzoF-ka6IBD",
  rateLimitMs: 60000,
  github: {
    owner: "arthyllery",
    repo: "pre-start",
    // Preferido si hay varios .apk en el release
    preferredApkName: "app-release.apk"
  },
  // Fallback si la API de GitHub falla (usa /latest/download/)
  apk: {
    version: "latest",
    url: "https://github.com/arthyllery/pre-start/releases/latest/download/app-release.apk",
    sha256: "",
    releaseUrl: "https://github.com/arthyllery/pre-start/releases/latest"
  }
};
