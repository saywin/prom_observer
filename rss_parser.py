import requests

def loadRSS(url: str, filename: str):
    """Завантажує XML з URL і зберігає у файл {filename}.xml"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        with open(f"{filename}.xml", "wb") as f:
            f.write(response.content)

        print(f"✅ XML завантажено: {filename}.xml")
        return True

    except Exception as e:
        print(f"❌ Помилка завантаження RSS/XML: {e}")
        return False