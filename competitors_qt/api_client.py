"""
HTTP-клиент к FastAPI backend (тот же API, что и у веб-интерфейса).
Базовый URL: переменная окружения COMPETITORS_API_URL или http://127.0.0.1:8000
"""
import mimetypes
import os
from pathlib import Path
from typing import Any, Dict

import requests


def _default_base_url() -> str:
    return os.getenv("COMPETITORS_API_URL", "http://127.0.0.1:8000").rstrip("/")


class APIClient:
    def __init__(self, base_url: str | None = None):
        self.base_url = base_url or _default_base_url()
        self.timeout = 120

    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", self.timeout)
        try:
            response = requests.request(method, url, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.ConnectionError:
            return {
                "success": False,
                "error": "Не удалось подключиться к серверу. Запустите backend "
                "(например: python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000).",
            }
        except requests.exceptions.Timeout:
            return {"success": False, "error": "Превышено время ожидания ответа от сервера."}
        except requests.exceptions.HTTPError as e:
            return {"success": False, "error": f"HTTP ошибка: {e}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def check_health(self) -> bool:
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except Exception:
            return False

    def analyze_text(self, text: str) -> Dict[str, Any]:
        return self._request("POST", "/analyze_text", json={"text": text})

    def analyze_image(self, image_path: str) -> Dict[str, Any]:
        try:
            path = Path(image_path)
            mime, _ = mimetypes.guess_type(path.name)
            if not mime or not mime.startswith("image/"):
                ext = path.suffix.lower()
                mime = {
                    ".png": "image/png",
                    ".jpg": "image/jpeg",
                    ".jpeg": "image/jpeg",
                    ".gif": "image/gif",
                    ".webp": "image/webp",
                }.get(ext, "image/jpeg")
            with path.open("rb") as f:
                files = {"file": (path.name, f, mime)}
                return self._request("POST", "/analyze_image", files=files)
        except FileNotFoundError:
            return {"success": False, "error": "Файл не найден"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def analyze_image_bytes(self, image_bytes: bytes, filename: str = "image.jpg") -> Dict[str, Any]:
        files = {"file": (filename, image_bytes, "image/jpeg")}
        return self._request("POST", "/analyze_image", files=files)

    def parse_demo(self, url: str) -> Dict[str, Any]:
        return self._request("POST", "/parse_demo", json={"url": url})

    def get_history(self) -> Dict[str, Any]:
        return self._request("GET", "/history")

    def clear_history(self) -> Dict[str, Any]:
        return self._request("DELETE", "/history")


api_client = APIClient()
