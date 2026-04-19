import requests
from config import FOOD_API_BASE, BEAUTY_API_BASE, REQUEST_TIMEOUT


def fetch_product(barcode: str) -> dict | None:
    barcode = barcode.strip()

    result = _query_api(FOOD_API_BASE, barcode)
    if result:
        result["source"] = "food"
        return result

    result = _query_api(BEAUTY_API_BASE, barcode)
    if result:
        result["source"] = "beauty"
        return result

    return None


def _query_api(base_url: str, barcode: str) -> dict | None:
    url = f"{base_url}/{barcode}.json"

    try:
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.ConnectionError:
        print("  [ERROR] No internet connection.")
        return None
    except requests.exceptions.Timeout:
        print("  [ERROR] Request timed out.")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"  [ERROR] HTTP error: {e}")
        return None
    except Exception as e:
        print(f"  [ERROR] Unexpected error: {e}")
        return None

    if data.get("status") != 1:
        return None

    product = data.get("product", {})
    return _extract_fields(product)


def _extract_fields(product: dict) -> dict:
    return {
        "name": product.get("product_name", "Unknown product"),
        "brand": product.get("brands", "Unknown brand"),
        "quantity": product.get("quantity", ""),
        "categories": product.get("categories", ""),
        "ingredients_text": product.get("ingredients_text", ""),
        "ingredients_list": [
            i.get("text", "") for i in product.get("ingredients", [])
        ],
        "nutriscore_grade": product.get("nutriscore_grade", "").upper(),
        "nova_group": product.get("nova_group", ""),
        "labels": product.get("labels", ""),
        "image_url": product.get("image_url", ""),
    }


def format_product_summary(product: dict) -> str:
    lines = []
    lines.append(f"\n{'='*50}")
    lines.append(f"Product   : {product['name']}")
    lines.append(f"Brand     : {product['brand']}")
    lines.append(f"Quantity  : {product['quantity']}")
    lines.append(f"Source DB : {product.get('source', 'unknown').upper()}")

    if product["nutriscore_grade"]:
        lines.append(f"Nutriscore: {product['nutriscore_grade']}")

    if product["nova_group"]:
        lines.append(f"NOVA Group: {product['nova_group']} (1=unprocessed, 4=ultra-processed)")

    if product["ingredients_text"]:
        lines.append(f"\nIngredients:")
        lines.append(f"  {product['ingredients_text'][:500]}")
        if len(product["ingredients_text"]) > 500:
            lines.append("  ... (truncated)")

    lines.append(f"{'='*50}")
    return "\n".join(lines)