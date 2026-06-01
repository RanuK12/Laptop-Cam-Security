# 🔴 Laptop-Cam-Security

**Lightweight motion-detection security system that turns your laptop webcam into a surveillance camera.**

Runs silently from the system tray. When you step away from your computer, it watches for movement — records video clips and sends you real-time **WhatsApp alerts** via Twilio. When you're back, just put it to sleep.

<br>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.9+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/opencv-4.x-green?logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/twilio-whatsapp-25D366?logo=whatsapp&logoColor=white" />
  <img src="https://img.shields.io/badge/platform-windows-lightgrey?logo=windows" />
</p>

---

## ✨ Features

- **Motion detection** — frame differencing with Gaussian blur to filter noise
- **Auto-recording** — saves `.avi` clips only when motion is detected, with a configurable buffer
- **WhatsApp alerts** — get notified instantly on your phone via Twilio (with spam throttling)
- **System tray app** — runs completely in the background, no windows cluttering your screen
- **Sleep mode** — pause surveillance with one click when you sit back down
- **Auto-rotation** — old recordings are automatically deleted to save disk space
- **Desktop shortcut** — one-time setup script creates a shortcut with a custom icon

---

## 🚀 Quick Start

### 1. Clone & install

```bash
git clone https://github.com/RanuK12/Laptop-Cam-Security.git
cd Laptop-Cam-Security
pip install -r requirements.txt
```

### 2. Configure Twilio

Copy the example env file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your Twilio info:

```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
MY_WHATSAPP_NUMBER=whatsapp:+1234567890
```

> **Note:** You need to set up the [Twilio WhatsApp Sandbox](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn) first. Send the join code from your WhatsApp to the sandbox number to link your phone.

### 3. Create desktop shortcut (optional, Windows)

```bash
python create_shortcut.py
```

### 4. Run

Double-click the **Security Cam** shortcut on your desktop, or:

```bash
python main.py
```

The app will appear as a small icon in your system tray (bottom-right, near the clock).

---

## 🎮 Usage

Right-click the tray icon to control the app:

| Option | Description |
|---|---|
| **Start surveillance** | Turns on the camera and begins monitoring. Icon turns 🔴 red |
| **Sleep mode** | Pauses everything. Use this when you're at your desk. Icon turns ⚫ gray |
| **Open recordings folder** | Opens the folder where video clips are saved |
| **Quit** | Stops the camera, saves any active recording, and exits |

### How it works

1. The webcam captures frames in a background thread (~20 FPS)
2. Each frame is compared to the previous one using OpenCV's frame differencing
3. If more than 1.5% of pixels changed → **motion detected**
4. Recording starts immediately and a WhatsApp alert is sent
5. Recording continues while there's motion + 5 seconds buffer after it stops
6. Alerts are throttled to 1 every 30 seconds to prevent spam

---

## ⚙️ Configuration

All settings are in `config.py`:

| Setting | Default | Description |
|---|---|---|
| `CAMERA_INDEX` | `0` | Webcam index (0 = default camera) |
| `MOTION_THRESHOLD` | `25` | Pixel sensitivity (0-255). Lower = more sensitive |
| `MOTION_MIN_AREA_PERCENT` | `1.5` | Min % of frame that must change to trigger |
| `RECORDING_BUFFER_SECS` | `5` | Extra seconds to record after motion stops |
| `MAX_RECORDINGS` | `50` | Auto-delete oldest clips beyond this limit |
| `NOTIFICATION_COOLDOWN_SECS` | `30` | Min seconds between WhatsApp messages |

---

## 📁 Project Structure

```
├── main.py               # Entry point — system tray app & orchestration
├── motion_detector.py     # Frame differencing motion detection engine
├── recorder.py            # Video clip recording with auto-rotation
├── notifier.py            # WhatsApp alerts via Twilio
├── config.py              # All settings & environment variable loading
├── launcher.pyw           # Windowless launcher with dependency checks
├── create_shortcut.py     # One-time setup: generates icon & desktop shortcut
├── requirements.txt       # Python dependencies
├── .env.example           # Template for Twilio credentials
└── recordings/            # Where video clips are saved
```

---

## 🛠️ Requirements

- Python 3.9+
- Windows (for system tray & desktop shortcut — core detection works on any OS)
- A webcam
- [Twilio account](https://www.twilio.com/try-twilio) (free trial works)

---

## 📄 License

MIT — use it, fork it, improve it.

---

---

<br>

# 🔴 Laptop-Cam-Security (Español)

**Sistema de seguridad liviano que convierte la webcam de tu laptop en una cámara de vigilancia.**

Corre silenciosamente desde la bandeja del sistema. Cuando te levantás de la computadora, detecta movimiento, graba clips de video y te manda **alertas por WhatsApp** en tiempo real via Twilio. Cuando volvés, lo ponés en reposo con un click.

---

## ✨ Características

- **Detección de movimiento** — diferencia de frames con filtro Gaussiano para reducir ruido
- **Grabación automática** — guarda clips `.avi` solo cuando detecta movimiento, con buffer configurable
- **Alertas por WhatsApp** — te avisa al instante en el celular via Twilio (con anti-spam)
- **App en bandeja del sistema** — corre 100% en segundo plano, sin ventanas molestas
- **Modo reposo** — pausá la vigilancia con un click cuando te sentás
- **Rotación automática** — borra las grabaciones más viejas para no llenar el disco
- **Acceso directo** — script de setup que crea un shortcut con icono en el escritorio

---

## 🚀 Inicio Rápido

### 1. Clonar e instalar

```bash
git clone https://github.com/RanuK12/Laptop-Cam-Security.git
cd Laptop-Cam-Security
pip install -r requirements.txt
```

### 2. Configurar Twilio

Copiá el archivo de ejemplo y completalo con tus credenciales:

```bash
cp .env.example .env
```

Editá `.env`:

```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=tu_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
MY_WHATSAPP_NUMBER=whatsapp:+54XXXXXXXXXX
```

> **Nota:** Primero tenés que activar el [Sandbox de WhatsApp en Twilio](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn). Enviá el código de unión desde tu WhatsApp al número del sandbox.

### 3. Crear acceso directo (opcional, Windows)

```bash
python create_shortcut.py
```

### 4. Ejecutar

Doble click en el acceso directo **Security Cam** en el escritorio, o:

```bash
python main.py
```

---

## 🎮 Uso

Click derecho en el icono de la bandeja del sistema:

| Opción | Qué hace |
|---|---|
| **Start surveillance** | Enciende la cámara y empieza a monitorear. Icono 🔴 rojo |
| **Sleep mode** | Pausa todo. Usalo cuando estás en la PC. Icono ⚫ gris |
| **Open recordings folder** | Abre la carpeta con los clips de video |
| **Quit** | Detiene la cámara, guarda la grabación activa y cierra |

### Cómo funciona

1. La webcam captura frames en un hilo en segundo plano (~20 FPS)
2. Cada frame se compara con el anterior usando diferencia de frames de OpenCV
3. Si más del 1.5% de los píxeles cambiaron → **movimiento detectado**
4. Empieza a grabar inmediatamente y envía alerta por WhatsApp
5. Sigue grabando mientras haya movimiento + 5 segundos de buffer
6. Las alertas tienen un cooldown de 30 segundos para no spamear

---

## ⚙️ Configuración

Todos los ajustes están en `config.py`:

| Ajuste | Default | Descripción |
|---|---|---|
| `CAMERA_INDEX` | `0` | Índice de la webcam (0 = cámara predeterminada) |
| `MOTION_THRESHOLD` | `25` | Sensibilidad de píxel (0-255). Menor = más sensible |
| `MOTION_MIN_AREA_PERCENT` | `1.5` | % mínimo del frame que tiene que cambiar |
| `RECORDING_BUFFER_SECS` | `5` | Segundos extra de grabación después del movimiento |
| `MAX_RECORDINGS` | `50` | Se borran los más viejos cuando se supera este límite |
| `NOTIFICATION_COOLDOWN_SECS` | `30` | Segundos mínimos entre mensajes de WhatsApp |

---

## 📄 Licencia

MIT — usalo, forkealo, mejoralo.

## Licencia

MIT — © 2026 Ranuk IT Solutions | ranuk.dev
