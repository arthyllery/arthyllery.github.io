# Publicar en Firebase Hosting

El repo ya incluye `firebase.json` y `.firebaserc`. Solo falta crear el proyecto en Google y desplegar.

## Lo que haces tú (checklist)

### 1. Crear el proyecto en Firebase

1. Entra en [Firebase Console](https://console.firebase.google.com/).
2. **Add project** → nombre visible ej. **Pre Start** (da igual para la URL).
3. **Project ID**: elige uno libre (ej. `prestart-app`). Es **único global** y define la URL:
   - `https://prestart-app.web.app`
   - `https://prestart-app.firebaseapp.com`
4. Si tu ID no es `prestart-app`, abre `.firebaserc` y cambia `"default"` por tu ID exacto.

### 2. Activar Hosting

En el proyecto → **Build** → **Hosting** → **Get started** (no hace falta subir nada desde la consola; lo harás con la CLI).

### 3. Instalar CLI e iniciar sesión (una vez por PC)

```bash
npm install -g firebase-tools
firebase login
```

### 4. Desplegar desde esta carpeta

```bash
cd "c:\Jordan\PreStart Pagina Web\arthyllery.github.io"
firebase use
firebase deploy --only hosting
```

Al terminar verás la URL `https://TU-PROJECT-ID.web.app`.

### 5. EmailJS — orígenes permitidos

En [EmailJS](https://dashboard.emailjs.com/) → tu servicio / cuenta → **Allowed Origins**, añade **cada** dominio donde sirves la web (sin barra final):

- `https://TU-PROJECT-ID.web.app`
- `https://TU-PROJECT-ID.firebaseapp.com`
- Si sigues usando GitHub Pages: `https://arthyllery.github.io`
- Si usas Cloudflare Workers: `https://app.pre-start.workers.dev`

### 6. reCAPTCHA — dominios

En [Google reCAPTCHA admin](https://www.google.com/recaptcha/admin) → tu clave del sitio → **Domains**, añade los mismos hosts **sin** `https://` (solo dominio), por ejemplo:

- `TU-PROJECT-ID.web.app`
- `TU-PROJECT-ID.firebaseapp.com`
- `arthyllery.github.io`
- `app.pre-start.workers.dev`
- `localhost` (para pruebas locales)

### 7. URL canónica y redes (si Firebase es la web principal)

Los rastreadores de WhatsApp/Twitter **no ejecutan JS**. Si quieres que el enlace al compartir apunte a Firebase, edita en `index.html` las meta `og:url`, `og:image`, `twitter:image` y `link rel="canonical"` con tu URL base (misma que en `config.js` → `site.url`).

### 8. (Opcional) Dominio propio

Firebase Console → Hosting → **Add custom domain** y sigue el asistente (registros DNS). Después añade ese dominio también en EmailJS y reCAPTCHA.

---

## Comandos útiles

| Acción | Comando |
|--------|---------|
| Vista previa local | `firebase emulators:start --only hosting` |
| Otro proyecto | `firebase use OTRO-ID` |
| Solo hosting | `firebase deploy --only hosting` |

## Notas

- El ID del proyecto **no se puede cambiar** después; la URL `.web.app` queda fija salvo que crees otro proyecto.
- No subas secretos: el Secret Key de reCAPTCHA va solo en EmailJS, no en el repo.
- Tras cada `git push` a GitHub **no** se actualiza Firebase automáticamente; hay que volver a `firebase deploy` (o configurar GitHub Actions más adelante).
