def build_order_payload(color=None):
    payload = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": "4",
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-09-10",
        "comment": "Saske, come back to Konoha",
    }
    if color is not None:
        payload["color"] = color
    return payload
