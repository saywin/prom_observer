import json
import os
import xml.etree.ElementTree as ET
from rss_parser import loadRSS

DATA_FILE = "data/suppliers.json"


def load_suppliers():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_suppliers(suppliers):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(suppliers, f, indent=2, ensure_ascii=False)


def find_product(xml_root, keyword):
    keyword = str(keyword).strip()

    for offer in xml_root.findall(".//offer"):
        name = (offer.findtext("name_ua") or offer.findtext("name") or "")
        vendor_code = (offer.findtext("vendorCode") or "").strip()
        offer_id = str(offer.get("id") or "").strip()

        available = offer.get("available") == "true"
        price = offer.findtext("price")

        # --- 1. Точний збіг по offer_id ---
        if keyword == offer_id:
            return {
                "id": vendor_code,
                "id_offer": offer_id,
                "name": name,
                "price": price,
                "available": available
            }

        # --- 2. Точний збіг по vendorCode ---
        if keyword == vendor_code:
            return {
                "id": vendor_code,
                "id_offer": offer_id,
                "name": name,
                "price": price,
                "available": available
            }

        # --- 3. Пошук по назві ---
        if keyword.lower() in name.lower():
            return {
                "id": vendor_code,
                "id_offer": offer_id,
                "name": name,
                "price": price,
                "available": available
            }

    return None


def add_product():
    suppliers = load_suppliers()
    if not suppliers:
        print("❗ Спочатку додайте постачальника.")
        return

    print("\n🧾 Доступні постачальники:")
    names = list(suppliers.keys())
    for i, name in enumerate(names):
        print(f"{i + 1}. {name}")

    try:
        index = int(input("Оберіть постачальника: ")) - 1
        supplier_name = names[index]
    except:
        print("❌ Невірний вибір.")
        return

    supplier = suppliers[supplier_name]
    loadRSS(supplier["url"], supplier_name)

    try:
        root = ET.parse(supplier_name + ".xml")
    except:
        print("❌ Неможливо завантажити XML.")
        return

    # === цикл пошуку товарів без повернення в меню ===
    while True:
        keyword = input("\nВведіть назву або ID товару (0 – вихід): ").strip()
        if keyword == "0":
            break

        product = find_product(root, keyword)
        if not product:
            print("❌ Не знайдено.")
            continue

        print(f"\n🔍 Знайдено:")
        print(f" • ID: {product['id']}")
        print(f" • Назва: {product['name']}")
        print(f" • Ціна: {product['price']}")
        print(f" • Наявність: {product['available']}")

        confirm = input("➕ Додати? (т/н): ").strip().lower()
        if confirm != "т":
            print("❌ Скасовано.")
            continue

        tracked = supplier.setdefault("tracked_products", {})

        product_id = product["id_offer"]  # 🔥 унікальний OFFER ID

        if product_id in tracked:
            print("⚠ Вже відстежується.")
        else:
            tracked[product_id] = {
                "vendor_code": product["id"],  # старий vendorCode (не унікальний)
                "name": product["name"],
                "price": product["price"],
                "available": product["available"]
            }
            save_suppliers(suppliers)
            print("✅ Додано.")