import httpx
from config import GITHUB_TOKEN, GIST_ID, GIST_FILENAME

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json",
}

def obtener_gist() -> str:
    """Retorna el contenido actual del archivo en el Gist como string JSON."""
    res = httpx.get(f"https://api.github.com/gists/{GIST_ID}", headers=HEADERS)
    res.raise_for_status()
    return res.json()["files"][GIST_FILENAME]["content"]

def actualizar_gist(contenido_json: str) -> None:
    """Reemplaza el contenido del archivo en el Gist con el string JSON dado."""
    payload = {"files": {GIST_FILENAME: {"content": contenido_json}}}
    res = httpx.patch(f"https://api.github.com/gists/{GIST_ID}", headers=HEADERS, json=payload)
    res.raise_for_status()
