import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent


def ensure_assets():
    need = [BASE / "assets" / "images" / "logo.png", BASE / "assets" / "sounds" / "click.wav"]
    if all(p.exists() for p in need):
        return
    print("Создаю картинки и звуки (нужен numpy)...")
    subprocess.run([sys.executable, str(BASE / "tools" / "generate_assets.py")], check=True)


if __name__ == "__main__":
    ensure_assets()
    from src.game import main
    main()
