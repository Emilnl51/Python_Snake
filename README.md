# Python Snake (retro snake game)

Quick setup and run instructions (macOS / Linux / Windows)

## Setup (recommended)
1. Create a virtual environment

```bash
python3 -m venv .venv
```

2. Activate the virtual environment

- macOS / Linux

```bash
source .venv/bin/activate
```

- Windows (PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

3. Upgrade packaging tools and install latest dependencies

```bash
python -m pip install --upgrade pip setuptools wheel
pip install -U pygame
```

4. Optional: freeze the installed

```bash
pip freeze > requirements.txt
```

5. Run the game

```bash
python snake_main.py
```