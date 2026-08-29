from database import search_products


class Chatbot:

    def __init__(self):
        print("Hummingbird Assistant started! 🐦")

    def understand_question(self, question):

        question = question.lower()

        category = None
        availability = None
        name = None

        # Categories
        if "milk" in question:
            category = "Milk"

        elif "food" in question:
            category = "Food"

        elif "egg" in question:
            category = "Eggs"

        # Specific products
        if "chapati ndengu" in question:
            name = "Chapati ndengu"

        elif "chapati" in question:
            name = "Chapati"

        elif "chips" in question:
            name = "Chips"

        elif "egg" in question:
            name = "A tray of eggs"

        elif "milk" in question:
            name = "Fresh milk"

        # Availability
        if "available" in question:
            availability = "available"

        return category, availability, name

    def answer(self, question):

        question = question.lower()

        category, availability, name = self.understand_question(question)

        results = search_products(
            category=category,
            availability=availability,
            name=name
        )

        if not results:
            return "Sorry, I couldn't find that product."

        # Cheapest
        if "cheapest" in question:

            cheapest = min(
                results,
                key=lambda product: product["price"]
            )

            return (
                f"The cheapest option is "
                f"{cheapest['name']} "
                f"({cheapest['unit']}) at "
                f"{cheapest['price']} "
                f"{cheapest['currency']}."
            )

        # Most expensive
        if "most expensive" in question:

            expensive = max(
                results,
                key=lambda product: product["price"]
            )

            return (
                f"The most expensive option is "
                f"{expensive['name']} "
                f"({expensive['unit']}) at "
                f"{expensive['price']} "
                f"{expensive['currency']}."
            )

        # Normal response
        response = "Here's what I found:\n"

        for product in results:

            response += (
                f"- {product['name']} | "
                f"{product['unit']} | "
                f"{product['price']} "
                f"{product['currency']}\n"
            )

        return response