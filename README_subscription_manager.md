# Subscription Manager

A simple Python project that keeps track of monthly digital subscriptions. It supports two plan types — streaming and learning — and calculates the fee for each one based on its selected add-ons.

## What You Can Do

- Create streaming subscriptions with up to four extra screens.
- Create learning subscriptions with an optional certificate add-on.
- View subscriber names, plan types, monthly fees and current status.
- Cancel a subscription using its booking ID.
- See the total monthly collection from active subscriptions only.
- Catch invalid names, prices and add-on values before they are accepted.

## A Quick Look at the OOP

| Concept | Where it is used |
|---|---|
| Classes and objects | Each subscription is represented by an object. |
| Inheritance | `StreamingSubscription` and `LearningSubscription` extend `Subscription`. |
| Method overriding | Each plan has its own `monthly_fee()` calculation. |
| Polymorphism | The manager calculates fees without checking the subscription type. |
| Composition | `SubscriptionManager` keeps a collection of subscription objects. |
| Validation | Constructors check names, prices and add-on limits. |

## Run It

You only need Python 3. No extra packages are required.

```bash
py subscription_manager.py
```

If you use macOS or Linux, run:

```bash
python3 subscription_manager.py
```

## Example

The sample run adds three subscriptions. The streaming plan for Aarav includes two extra screens, and Meera's learning plan includes a certificate.

```text
SUBSCRIPTION MANAGER

ID | Subscriber     | Plan             | Monthly Fee | Status
------------------------------------------------------------------------
 1 | Aarav          | Streaming        | Rs.  399.00 | Active
 2 | Meera          | Learning         | Rs.  649.00 | Active
 3 | Riya           | Streaming        | Rs.  199.00 | Active

Active monthly collection: Rs. 1247.00

After cancelling the first subscription:

ID | Subscriber     | Plan             | Monthly Fee | Status
------------------------------------------------------------------------
 1 | Aarav          | Streaming        | Rs.  399.00 | Cancelled
 2 | Meera          | Learning         | Rs.  649.00 | Active
 3 | Riya           | Streaming        | Rs.  199.00 | Active

Updated monthly collection: Rs. 848.00
```

## Ideas to Extend It

- Search for a subscription by subscriber name.
- Add a yearly payment option.
- Store subscription records in a file so they remain available after the program closes.

---

*One more practical exercise in Python classes, inheritance and polymorphism.*
