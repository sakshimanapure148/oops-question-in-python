# Subscription Manager

A small Python OOP project to keep track of monthly digital subscriptions. It includes streaming and learning plans with different optional charges.

## Features

- Add different types of subscription objects.
- Calculate monthly fees based on each plan.
- Cancel a subscription using its ID.
- Display subscription details and active status.
- Calculate the monthly collection from active subscriptions.
- Validate names, prices and add-on values.

## OOP Concepts

- **Classes and objects:** create subscriptions and manage them.
- **Inheritance:** streaming and learning plans extend the base Subscription class.
- **Method overriding:** each plan calculates its own monthly fee.
- **Polymorphism:** the manager calls monthly_fee() without needing to know the plan type.
- **Encapsulation:** subscription status is changed through the cancel() method.
- **Composition:** the manager stores subscription objects.

## Run the Project

```bash

python subscription_manager.py

```

On Windows:

```bash

py subscription_manager.py

```

No external packages are required.

## Sample Output

```text
SUBSCRIPTION MANAGER

ID | Subscriber     | Plan             | Monthly Fee | Status
------------------------------------------------------------------------
 1 | Aarav          | Streaming        | Rs. 399.00 | Active
 2 | Meera          | Learning         | Rs. 649.00 | Active
 3 | Riya           | Streaming        | Rs. 199.00 | Active

Active monthly collection: Rs. 1247.00

After cancelling the first subscription:
...
Updated monthly collection: Rs. 848.00
```

## Try Next

Add a search option to find a subscription by subscriber name, or add a yearly payment summary.
