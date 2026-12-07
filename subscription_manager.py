"""A small OOP project for managing monthly digital subscriptions."""


class Subscription:
    """Common details shared by every subscription."""

    def __init__(self, subscriber, plan_name, base_price):
        if not subscriber.strip():
            raise ValueError("Subscriber name cannot be empty.")
        if base_price <= 0:
            raise ValueError("Base price must be greater than zero.")

        self.subscriber = subscriber.strip()
        self.plan_name = plan_name
        self.base_price = float(base_price)
        self.active = True

    def monthly_fee(self):
        return self.base_price

    def cancel(self):
        if not self.active:
            return False
        self.active = False
        return True

    def display_details(self):
        status = "Active" if self.active else "Cancelled"
        return (
            f"{self.subscriber:<14} | {self.plan_name:<16} | "
            f"Rs. {self.monthly_fee():>7.2f} | {status}"
        )


class StreamingSubscription(Subscription):
    """Streaming plan with an optional extra-screen charge."""

    def __init__(self, subscriber, base_price, extra_screens=0):
        if extra_screens < 0 or extra_screens > 4:
            raise ValueError("Extra screens must be between 0 and 4.")
        super().__init__(subscriber, "Streaming", base_price)
        self.extra_screens = extra_screens

    def monthly_fee(self):
        return self.base_price + (self.extra_screens * 50)


class LearningSubscription(Subscription):
    """Learning plan with an optional certificate add-on."""

    def __init__(self, subscriber, base_price, certificate=False):
        super().__init__(subscriber, "Learning", base_price)
        self.certificate = certificate

    def monthly_fee(self):
        certificate_fee = 150 if self.certificate else 0
        return self.base_price + certificate_fee


class SubscriptionManager:
    """Stores subscriptions and provides simple management operations."""

    def __init__(self):
        self.subscriptions = []
        self.next_id = 1

    def add_subscription(self, subscription):
        if not isinstance(subscription, Subscription):
            raise TypeError("Please add a valid Subscription object.")

        record = {"id": self.next_id, "subscription": subscription}
        self.subscriptions.append(record)
        self.next_id += 1
        return record["id"]

    def cancel_subscription(self, subscription_id):
        for record in self.subscriptions:
            if record["id"] == subscription_id:
                return record["subscription"].cancel()
        return False

    def show_subscriptions(self):
        if not self.subscriptions:
            print("No subscriptions have been added yet.")
            return

        print("\nID | Subscriber     | Plan             | Monthly Fee | Status")
        print("-" * 72)
        for record in self.subscriptions:
            item = record["subscription"]
            print(f"{record['id']:>2} | {item.display_details()}")

    def monthly_collection(self):
        return sum(
            record["subscription"].monthly_fee()
            for record in self.subscriptions
            if record["subscription"].active
        )


def main():
    manager = SubscriptionManager()

    first_id = manager.add_subscription(
        StreamingSubscription("Aarav", 299, extra_screens=2)
    )
    manager.add_subscription(
        LearningSubscription("Meera", 499, certificate=True)
    )
    manager.add_subscription(
        StreamingSubscription("Riya", 199)
    )

    print("SUBSCRIPTION MANAGER")
    manager.show_subscriptions()
    print(f"\nActive monthly collection: Rs. {manager.monthly_collection():.2f}")

    manager.cancel_subscription(first_id)
    print("\nAfter cancelling the first subscription:")
    manager.show_subscriptions()
    print(f"\nUpdated monthly collection: Rs. {manager.monthly_collection():.2f}")


if __name__ == "__main__":
    main()
