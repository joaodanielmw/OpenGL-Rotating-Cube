# OpenGL Rotating Cube
![Spinning Cube](/docs/final.gif)

## Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/joaodanielmw/OpenGL-Rotating-Cube.git
cd OpenGL-Rotating-Cube
```

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Windows (CMD)**
```bat
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

> **Note:** if PowerShell blocks the activation script, run
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` and try again.

## Usage

With the virtual environment activated, run:

```bash
python src/main.py
```