import xml.etree.ElementTree as ET
from add_supplier import load_suppliers, save_suppliers
from add_product import find_product
from logger import log_change_to_csv
from rss_parser import loadRSS


def check_updates():
    suppliers = load_suppliers()
    if not suppliers:
        print("❗ Немає постачальників.")
        return

    for supplier_name, supplier in suppliers.items():
        print(f"\n=== Перевіряю: {supplier_name} ===")

        loadRSS(supplier["url"], supplier_name)

        try:
            root = ET.parse(supplier_name + ".xml")
        except Exception as e:
            print(f"❌ XML помилка: {e}")
            continue

        tracked = supplier.get("tracked_products", {})

        for product_id, old in tracked.items():
            new = find_product(root, product_id)

            if not new:
                print(f"❗ Товар {product_id} видалено з XML.")
                continue

            changes = []

            if new["price"] != old["price"]:
                changes.append(f"💲 Ціна: {old['price']} → {new['price']}")

            if new["available"] != old["available"]:
                if new["available"] is False:
                    changes.append(f"📦 Нема в наявності")
                if new["available"] is True:
                    changes.append(f"📦 Знову в наявності")


            if new["name"].strip().lower() != old["name"].lower():
                changes.append(f"🏷 Назва змінена")

            if changes:
                print(f"\n🔄 Зміни для {product_id}:")
                for c in changes:
                    print(" •", c)
                    log_change_to_csv(
                        supplier_name,
                        product_id,
                        old["name"],
                        c
                    )

                tracked[product_id] = {
                    "name": new["name"],
                    "price": new["price"],
                    "available": new["available"]
                }
                save_suppliers(suppliers)

    print("\n✔ Перевірку завершено.")