import json
import os

DATA_FILE = "data/suppliers.json"


def load_suppliers():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_suppliers(suppliers):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(suppliers, f, indent=2, ensure_ascii=False)


def add_supplier():
    suppliers = load_suppliers()

    name = input("Введіть назву постачальника: ").strip()
    if name in suppliers:
        print("⚠ Постачальник вже існує.")
        return

    url = input("Введіть URL XML фіда постачальника: ").strip()

    suppliers[name] = {
        "url": url,
        "tracked_products": {}
    }

    save_suppliers(suppliers)
    print(f"✅ Постачальника '{name}' додано.")