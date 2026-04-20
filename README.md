# 🚀 Portfolio — Roberto Calisi

Portfolio professionale di **Roberto Calisi**, Data Analyst.

Sito dark-themed con personaggio 3D animato, timeline esperienze, progetti, form contatti e backend Flask opzionale.

---

## 📦 Struttura del progetto

```
Portfolio_Roberto/
├── index.html              ← Pagina principale
├── css/
│   └── style.css           ← Stili (dark theme, responsive, animazioni)
├── js/
│   └── main.js             ← Interazioni (typing, counter, scroll, form)
├── assets/
│   └── images/
│       ├── hero-character.svg    ← Personaggio 3D hero
│       ├── about-character.svg   ← Personaggio che saluta
│       └── favicon.svg
├── backend/
│   ├── app.py              ← Server Flask (opzionale, per il form)
│   └── requirements.txt
├── .gitignore
├── .nojekyll               ← Forza GitHub Pages a servire i file as-is
└── README.md
```

---

## 🖥️ Esecuzione locale

### Opzione 1 — Solo frontend (niente Python)

Basta aprire `index.html` nel browser. Oppure:

```bash
# Server HTTP semplice con Python
cd Portfolio_Roberto
python3 -m http.server 8000
# Apri http://localhost:8000
```

> Il form contatti userà automaticamente il fallback `mailto:`.

### Opzione 2 — Con il backend Flask

```bash
cd Portfolio_Roberto/backend
python3 -m venv venv
source venv/bin/activate      # macOS / Linux
# venv\Scripts\activate       # Windows

pip install -r requirements.txt
python app.py
# Apri http://localhost:5000
```

Il server Flask serve anche i file statici del frontend, quindi tutto gira su una sola porta.

#### Configurare l'invio email (opzionale)

Crea un file `.env` o esporta queste variabili prima di avviare:

```bash
export SMTP_HOST=smtp.gmail.com
export SMTP_PORT=587
export SMTP_USER=robertocalisi5@gmail.com
export SMTP_PASSWORD=la-tua-app-password-gmail
export RECIPIENT_EMAIL=robertocalisi5@gmail.com
```

> Per Gmail serve una [App Password](https://myaccount.google.com/apppasswords) (non la password dell'account).

Se SMTP non è configurato, i messaggi vengono comunque loggati in `backend/messages.log`.

---

## 🚢 Deploy su GitHub

### ✅ Opzione consigliata — GitHub Pages (solo frontend, gratis)

GitHub Pages serve solo file statici. Funziona perfettamente perché il form ha il fallback `mailto:` integrato.

#### 1. Crea un repository su GitHub

1. Vai su [github.com/new](https://github.com/new)
2. **Repository name**: `portfolio` (oppure `roberto-calisi.github.io` per avere il dominio diretto)
3. Pubblico (pubblico consigliato per GitHub Pages gratis)
4. **Non** aggiungere README o .gitignore (li abbiamo già)
5. Clic su **Create repository**

#### 2. Inizializza Git e pusha

Apri il terminale nella cartella `Portfolio_Roberto`:

```bash
cd /Users/robertocalisi/Desktop/Portfolio_Roberto

git init
git add .
git commit -m "Initial commit - Portfolio Roberto Calisi"
git branch -M main

# Sostituisci USERNAME con il tuo username GitHub
git remote add origin https://github.com/USERNAME/portfolio.git
git push -u origin main
```

> Se è la prima volta, GitHub ti chiederà di autenticarti. Puoi usare un **Personal Access Token** creato qui: [github.com/settings/tokens](https://github.com/settings/tokens)

#### 3. Abilita GitHub Pages

1. Vai nel tuo repo → **Settings** → **Pages** (menu sinistro)
2. **Source**: `Deploy from a branch`
3. **Branch**: `main` — Folder: `/ (root)` → **Save**
4. Aspetta 1-2 minuti
5. Il sito sarà online su: `https://USERNAME.github.io/portfolio/`

✅ **Fatto!** Ogni volta che fai `git push`, il sito si aggiorna automaticamente.

---

### 🐍 Opzione alternativa — Deploy con backend Flask (Render)

Se vuoi il backend Python per gestire davvero il form:

#### 1. Crea un account su [Render.com](https://render.com) (gratis)

#### 2. Crea un file `render.yaml` nella root del progetto:

```yaml
services:
  - type: web
    name: portfolio-roberto
    env: python
    buildCommand: "pip install -r backend/requirements.txt"
    startCommand: "cd backend && gunicorn app:app"
    envVars:
      - key: SMTP_USER
        sync: false
      - key: SMTP_PASSWORD
        sync: false
```

#### 3. Pusha su GitHub, poi su Render:

1. **New +** → **Web Service**
2. Collega il repo GitHub
3. Render rileva `render.yaml` e configura tutto
4. Imposta le variabili d'ambiente SMTP nei settings del servizio
5. Deploy automatico → ottieni URL tipo `https://portfolio-roberto.onrender.com`

---

## 🎨 Personalizzare il sito

- **Testi** → modifica `index.html`
- **Colori** → variabili CSS in cima a `css/style.css` (sezione `:root`)
- **Personaggio** → sostituisci `assets/images/hero-character.svg` con una tua immagine
- **Progetti** → duplica un `.project-card` in `index.html` e cambia contenuto
- **Frasi animate** → array `phrases` in `js/main.js` (linea ~83)

---

## 🛠️ Tech Stack

- **Frontend**: HTML5, CSS3 (Custom Properties, Grid, Flexbox), Vanilla JavaScript (ES6+)
- **Backend**: Python 3, Flask, Flask-CORS (opzionale)
- **Fonts**: Space Grotesk + JetBrains Mono (Google Fonts)
- **Deploy**: GitHub Pages (static) o Render (full-stack)

---

## 📧 Contatti

- **Email**: [robertocalisi5@gmail.com](mailto:robertocalisi5@gmail.com)
- **Luogo**: Bari, Italia

---

Fatto con ❤️ e ☕
