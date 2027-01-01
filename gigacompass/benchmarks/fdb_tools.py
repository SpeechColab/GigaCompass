"""In-memory fixtures for FDB v3. Calls never reach real tools or reference answers."""
from ..datasets import encode

VERSION = "fdb-local-tools-v1"


def result(name, args):
    """Deterministic responses, including fields referenced by later calls."""
    get = args.get
    if name == "track_order":
        return dict(order_id=get("order_id"), shipping_status="In transit")
    if name == "search_products":
        price = max(1, float(get("max_price") or 50) - 5)
        item = dict(product_id="P101", name=get("query"), price=price)
        return dict(products=[item], cheapest_product_id=item["product_id"])
    if name == "add_to_cart":
        return dict(product_id=get("product_id"), quantity=get("quantity", 1))
    if name == "search_apartments":
        item = dict(address="10 Park Street", city=get("city"), beds=get("bedrooms"),
                    price=max(1, float(get("max_price") or 1500) - 100))
        return dict(apartments=[item], results=[item], cheapest_apartment_address=item["address"])
    if name == "calculate_commute":
        return dict(duration_mins=25, mode=get("mode", "driving"))
    if name == "update_search_filter":
        return dict(filter_updated=get("filter_name"), new_value=get("value"))
    if name == "search_flights":
        return dict(flights=[dict(flight_id="GC101", date=get("date"), destination=get("destination"))])
    if name == "book_flight":
        return dict(booking_ref="DEMO101", passenger=get("passenger_name"))
    if name == "update_identity_doc":
        return dict(updated_doc=get("doc_type"), masked_number=str(get("doc_number", ""))[-4:])
    if name == "get_card_benefits":
        return dict(card_type=get("card_type"), benefits=["Cashback"])
    if name == "get_exchange_rate":
        rate = 1.1 if get("from_currency") == "EUR" else 0.9
        return dict(rate=rate, converted_amount=round(float(args["amount"]) * rate, 2))
    if name == "modify_autopay":
        return dict(autopay_enabled=True, bill=get("bill_type"), source=get("source_account"))
    return {"status": "error", "error": "unknown tool"}


class Callbacks:
    def __init__(self, tools):
        self.names = {t["name"] for t in tools}
        self.events = []

    def __call__(self, cid, call):
        name, args = call["function"], call["args"]
        try:
            if name not in self.names:
                output = dict(status="error", error="undeclared tool")
            else:
                output = {"status": "success", **result(name, args)}
            encode(output)
        except (TypeError, KeyError, ValueError, OverflowError):
            output = dict(status="error", error="invalid arguments")
        self.events.append(dict(call_id=cid, function=name, output=output))
        return encode(output)
