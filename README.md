# Quick Note Application

A simple one-page note-taking app built with **Python, Flask, SQLite, HTML, CSS and JavaScript Fetch API**. Notes are stored in a local SQLite database, so they remain available after the Flask server is restarted.

## Features

- Add notes without refreshing the page.
- Load and display saved notes newest first.
- Store notes permanently in SQLite (`notes.db`).
- Validate empty notes in the browser **and on the server**.
- JSON API endpoints: `GET /notes` and `POST /notes`.
- Responsive layout for desktop and mobile.

## Project structure

```text
quick-note-application/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── screenshots/
    └── app-preview.png
```

The `notes.db` file is generated automatically the first time the app runs. It is intentionally excluded from Git.

## Requirements

- Python 3.9 or newer
- pip (Python package installer)
- A web browser

## Setup and run

### 1. Download or clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/quick-note-application.git
cd quick-note-application
```

If you downloaded the ZIP from GitHub, extract it and open the extracted `quick-note-application` folder in VS Code.

### 2. Create a virtual environment (recommended)

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this command for the current terminal session, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

Open this address in your browser:

http://127.0.0.1:5000

Stop the server with `Ctrl + C` in the terminal.

> **Windows tip:** If `python` is not recognized, try `py --version`, then use `py -m pip install -r requirements.txt` and `py app.py`. If neither `python` nor `py` works, install Python from https://www.python.org/downloads/ and enable **Add Python to PATH** during installation. You may need to close and reopen VS Code.

## API documentation

### `GET /notes`

Returns all notes as JSON, newest first.

Example response:

```json
[
  {
    "id": 2,
    "text": "My second note",
    "created_at": "2026-12-11T08:30:00+00:00"
  },
  {
    "id": 1,
    "text": "My first note",
    "created_at": "2026-12-11T08:25:00+00:00"
  }
]
```

### `POST /notes`

Creates a note. Send a JSON request body:

```json
{
  "text": "Remember to finish my project"
}
```

Successful response: HTTP `201 Created`, containing the saved note.

An empty or whitespace-only note is rejected by the backend with HTTP `400 Bad Request`:

```json
{
  "error": "Note cannot be empty."
}
```

## Test the requirements

1. Start the app and save two different notes. Confirm the newest appears first.
2. Refresh the browser. Both notes should still be displayed.
3. Stop the Flask server with `Ctrl + C`, start it again with `python app.py`, and refresh. The notes should still exist because they are stored in SQLite.
4. Try saving an empty note in the UI. The browser shows a validation message.
5. Confirm server-side validation independently. With the app running, open a second terminal and run:

**PowerShell:**

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:5000/notes -ContentType "application/json" -Body '{"text":"   "}'
```

The request should fail with HTTP 400 and the message `Note cannot be empty.` This verifies that validation is not limited to the browser.

## Screenshot

See [`screenshots/app-preview.png`](screenshots/app-preview.png) for the interface preview. For your final submission, run the app, add one or two example notes, take a screenshot of the running page, and replace this preview with your actual application screenshot.

## GitHub submission

1. Create a **public** repository on GitHub named `quick-note-application`.
2. Upload the contents of this project folder (not the ZIP file itself).
3. Make sure `README.md`, `app.py`, `requirements.txt`, `templates/`, `static/`, and `screenshots/` are included.
4. Do not upload `.venv/`, `__pycache__/`, or `notes.db`.
5. Open the repository page and confirm it is Public and the README is displayed.

## Technologies used

- Python
- Flask
- SQLite
- HTML5 and CSS3
- JavaScript Fetch API
