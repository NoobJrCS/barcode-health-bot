from lookup import fetch_product, format_product_summary

TEST_BARCODES = [
    ("3017620422003", "Nutella (food)"),
    ("3600522396581", "Garnier shampoo (beauty)"),
    ("0000000000000", "Invalid barcode — should return not found"),
]

def test_single(barcode: str, label: str):
    print(f"\nTesting: {label}")
    print(f"Barcode : {barcode}")

    product = fetch_product(barcode)

    if product is None:
        print("Result  : NOT FOUND in either database")
    else:
        print(format_product_summary(product))

if __name__ == "__main__":
    for barcode, label in TEST_BARCODES:
        test_single(barcode, label)

    print("\n--- Custom lookup ---")
    user_barcode = input("Enter a barcode to test (or press Enter to skip): ").strip()
    if user_barcode:
        product = fetch_product(user_barcode)
        if product:
            print(format_product_summary(product))
        else:
            print("Product not found in either database.")