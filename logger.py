import csv
import os
from datetime import datetime

LOG_FILE = "data/changes.csv"

def log_change_to_csv(supplier_name, product_id, product_name, change_text):
    """Записує зміну параметрів товару у CSV-лог."""
    os.makedirs("data", exist_ok=True)

    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter=';')

        if not file_exists:
            writer.writerow(["Час", "Постачальник", "ID товару", "Назва", "Зміна"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            supplier_name,
            product_id,
            product_name,
            change_text
        ])