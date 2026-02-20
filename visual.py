import matplotlib.pyplot as plt
from storage import load_bills

def plot_category_pie():
    bills = load_bills()
    category_sum = {}
    for b in bills:
        cat = b.category
        category_sum[cat] = category_sum.get(cat, 0) + b.amount
    plt.figure(figsize=(6,6))
    plt.pie(category_sum.values(), labels=category_sum.keys(), autopct='%1.1f%%')
    plt.title("bill_book")
    plt.show()