import requests

BASE = "http://127.0.0.1:5000"

while True:
    print("\n1 View\n2 Add\n3 Delete\n4 Scan\n0 Exit")
    c = input("Choice: ")

    if c == "1":
        print(requests.get(f"{BASE}/products").json())

    elif c == "2":
        name = input("Name: ")
        qty = input("Qty: ")
        price = input("Price: ")

        print(requests.post(f"{BASE}/products", json={
            "name": name,
            "quantity": qty,
            "price": price
        }).json())

    elif c == "3":
        id = input("ID: ")
        print(requests.delete(f"{BASE}/products/{id}").json())

    elif c == "4":
        barcode = input("Barcode: ")
        print(requests.get(f"{BASE}/scan/{barcode}").json())

    elif c == "0":
        break