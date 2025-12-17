messages = []

MENU = {
    "dinner": {
        "Starters": {
            "Tomato Soup": 5.99,
            "Chicken Tikka": 7.49,
            "Veg Spring Rolls": 6.49
        },
        "Mains": {
            "Butter Chicken": 12.99,
            "Paneer Tikka Masala": 11.49,
            "Beef Biriyani": 13.49,
            "Veg Fried Rice": 9.99
        },
        "Sides": {
            "Garlic Naan": 2.99,
            "Basmati Rice": 2.49,
            "Green Salad": 3.99
        },
        "Desserts": {
            "Gulab Jamun": 4.49,
            "Kheer": 4.99,
            "Ice Cream": 3.99
        },
        "Drinks": {
            "Mango Lassi": 3.99,
            "Masala Chai": 2.49,
            "Soft Drinks": 2.49
        }
    }
}

def format_menu(category):
    cat = MENU.get(category)
    if not cat:
        return "Sorry, that menu is not available."
    lines = [f"{category.title()} Menu:"]
    for section, items in cat.items():
        lines.append(f"\n{section}:")
        for name, price in items.items():
            lines.append(f"- {name} — ${price:.2f}")
    lines.append("\nReply with an item name to order or ask for recommendations.")
    return "\n".join(lines)

def find_item(name, category="dinner"):
    cat = MENU.get(category, {})
    for section, items in cat.items():
        for item, price in items.items():
            if name.lower() in item.lower():
                return item, price, section
    return None

def ask_order(history):
    last = history[-1]["content"] if history else ""
    text = last.strip()
    low = text.lower()

    if any(k in low for k in ["menu", "dinner menu", "show menu", "list"]):
        return format_menu("dinner")

    if any(k in low for k in ["recommend", "suggest", "what should i eat"]):
        return "Popular picks: Butter Chicken, Paneer Tikka Masala, and Mango Lassi. Want details or to order one?"

    if any(k in low for k in ["order", "add", "buy"]):
        tokens = low.replace("order", "").replace("add", "").replace("buy", "").strip()
        found = find_item(tokens) if tokens else None
        if found:
            item, price, section = found
            return f"Added {item} ({section}) — ${price:.2f}. Anything else?"
        return "Tell me the item name to order (e.g., Butter Chicken, Garlic Naan)."

    found = find_item(text)
    if found:
        item, price, section = found
        return f"{item} is in {section} — ${price:.2f}. Reply 'order {item}' to add it."

    return "I can show the dinner menu, recommend dishes, or place orders. Try: 'Show me the dinner menu' or 'Order Butter Chicken'."
