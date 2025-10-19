# Stock Portfolio Tracker

# portfolio is a dictionary with stock symbol as key
# value is another dictionary storing quantity & price
portfolio = {}

# Function to add stock
def add_stock(symbol, quantity, price):
    if symbol in portfolio:
        portfolio[symbol]['quantity'] += quantity
    else:
        portfolio[symbol] = {'quantity': quantity, 'price': price}

# Function to remove stock
def remove_stock(symbol, quantity):
    if symbol in portfolio:
        if portfolio[symbol]['quantity'] > quantity:
            portfolio[symbol]['quantity'] -= quantity
        else:
            del portfolio[symbol]

# Function to calculate portfolio value
def total_value():
    value = 0
    for stock, details in portfolio.items():
        value += details['quantity'] * details['price']
    return value

# Function to display portfolio
def show_portfolio():
    print("\nYour Portfolio:")
    for stock, details in portfolio.items():
        print(f"{stock} - {details['quantity']} shares at ₹{details['price']} each")
    print("Total Value: ₹", total_value())

# Sample usage
add_stock("TCS", 10, 3500)
add_stock("INFY", 5, 1500)
add_stock("HDFC", 8, 2800)

show_portfolio()

remove_stock("INFY", 2)

show_portfolio()
