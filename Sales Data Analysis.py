
# SALES DATA ANALYSIS USING PYTHON

# Sales Dataset
products = ["Laptop", "Mobile", "Tablet", "Headphones", "Laptop",
            "Mobile", "Tablet", "Headphones", "Mobile", "Laptop"]

quantities = [2, 5, 3, 6, 1, 4, 2, 5, 2, 3]

prices = [50000, 15000, 20000, 2000, 50000,
          15000, 20000, 2000, 15000, 50000]

sales = []

# Calculate Total Sales
for i in range(len(products)):
    total = quantities[i] * prices[i]
    sales.append(total)

# Display Sales Data
print("========== SALES DATA ==========")
print("Product\t\tQuantity\tPrice\t\tTotal Sales")

for i in range(len(products)):
    print(products[i], "\t", quantities[i], "\t\t",
          prices[i], "\t\t", sales[i])

# Calculate Total Revenue
total_revenue = sum(sales)
print("\nTotal Revenue: Rs.", total_revenue)

# Calculate Total Quantity
total_quantity = sum(quantities)
print("Total Quantity Sold:", total_quantity)

# Product-wise Sales
print("\n========== PRODUCT-WISE SALES ==========")

unique_products = []

for product in products:
    if product not in unique_products:
        unique_products.append(product)

product_totals = []
product_quantities = []

for product in unique_products:
    amount = 0
    quantity = 0

    for i in range(len(products)):
        if products[i] == product:
            amount += sales[i]
            quantity += quantities[i]

    product_totals.append(amount)
    product_quantities.append(quantity)

    print(product, "- Rs.", amount)

# Find Best-Selling Product
best_index = product_quantities.index(max(product_quantities))

print("\nBest-Selling Product:",
      unique_products[best_index])

# Find Highest Revenue Product
high_index = product_totals.index(max(product_totals))

print("Highest Revenue Product:",
      unique_products[high_index])

# Final Summary
print("\n========== FINAL SUMMARY ==========")
print("Total Revenue: Rs.", total_revenue)
print("Total Quantity:", total_quantity)
print("Best-Selling Product:", unique_products[best_index])
print("Highest Revenue:", unique_products[high_index])

print("\nSales Data Analysis Completed Successfully!")
