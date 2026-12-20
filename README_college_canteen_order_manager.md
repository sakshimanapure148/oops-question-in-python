# College Canteen Order Manager

A simple Python project to manage food items and customer orders in a college canteen.

## File

`college_canteen_order_manager.py`

## Features

- Add food items with price and available stock.
- View the canteen menu.
- Place an order with the customer's name.
- Get a separate token number for every order.
- Check stock before adding food to an order.
- Search an order using its token number.
- Update order status from Pending to Preparing, Ready and Collected.
- Cancel a pending order and return its items to the stock.
- View all orders.
- Check sales from collected orders.
- Save menu and order records in a JSON file.

## Run the Project

Open the terminal in this folder and run:

```bash
py college_canteen_order_manager.py
```

You can also use:

```bash
python college_canteen_order_manager.py
```

## Data File

The program creates `canteen_orders.json` automatically when records are saved. Keep this file in the same folder as the Python program.

## OOP Concepts

- **Class and object:** `MenuItem`, `FoodOrder` and `CanteenManager`.
- **Constructor:** `__init__()` sets the starting values.
- **Methods:** Each method handles one canteen task.
- **Object interaction:** The manager works with menu and order objects.
- **Lists and dictionaries:** Store menu items and order details.
- **File handling:** Save and load records with JSON.
- **Validation:** Check item IDs, prices, quantities and order status.

## Practice Challenge

Add a feature to search food items by name and show only items that are in stock.
