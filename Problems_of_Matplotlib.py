
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("company_sales_data.csv") 

print(data)

# Exercise 1: Read Total profit of all months and show it using a line plot
# Total profit data provided for each month. Generated line plot must include the following properties: –

# X label name = Month Number
# Y label name = Total profit

# total_profit = data['total_profit']
# month_number = data['month_number']

# plt.plot(month_number, total_profit)
# plt.title('Company Profit Over Month', family = 'serif')
# plt.xlabel('Month Number',  family = 'serif')
# plt.ylabel('Total Profit',  family = 'serif')
# plt.xticks(month_number)

# plt.tight_layout()
# plt.show()


# Exercise 2: Get total profit of all months and show line plot with the following Style properties
# Generated line plot must include following Style properties: –

# Line Style dotted and Line-color should be red
# Show legend at the lower right location.
# X label name = Month Number
# Y label name = Sold units number
# Add a circle marker.
# Line marker color as read
# Line width should be 3

# total_units = data['total_units']
# month_number = data['month_number']

# plt.plot(month_number, total_units, label = 'Profit data of last year', color = 'r', linestyle = '--', marker = 'o', markerfacecolor = 'black', linewidth = 3)
# plt.title('Company Sales Data Of Last Year', family = 'serif')
# plt.xlabel('Month Number',  family = 'serif')
# plt.ylabel('Sold Units Number',  family = 'serif')
# plt.xticks(month_number)
# plt.tight_layout()
# plt.legend(loc = 'lower right')
# plt.show()


# Exercise 3: Read all product sales data and show it  using a multiline plot
# Display the number of units sold per month for each product using multiline plots. (i.e., Separate Plotline for each product ).

# month_number = data['month_number']

# products = {
#     'facecream': 'Facecream',
#     'toothpaste': 'ToothPaste',
#     'facewash': 'Facewash',
#     'shampoo': 'Shampoo',
#     'bathingsoap': 'BathingSoap'}

# for col, name in products.items():
#     plt.plot(month_number, data[col], label = f"{name} Sales Data", marker = 'o')


# plt.xlabel('Month Number', family ='serif')
# plt.ylabel('Products', family = 'serif')
# plt.xticks(month_number)
# plt.legend(loc = 'upper left')
# plt.tight_layout()

# plt.show()


# Exercise 4: Read toothpaste sales data of each month and show it using a scatter plot
# Also, add a grid in the plot. gridline style should “–“.

# month_number = data['month_number']
# toothpaste = data['toothpaste']

# plt.scatter(month_number, toothpaste, color = "#36CCFA", label = 'ToothPaste Sales Data')
# plt.xlabel('Month Number', family ='serif')
# plt.ylabel('No of Units Sold', family ='serif')
# plt.xticks(month_number)
# plt.grid(True,linewidth = 1, axis = 'both', linestyle = '--')

# plt.show()


# Exercise 5: Read face cream and facewash product sales data and show it using the bar chart
# The bar chart should display the number of units sold per month for each product. Add a separate bar for each product in the same chart.

# month_number = data['month_number']

# plt.bar(month_number, data['facewash'], label = 'Facewash Sales Data', width=0.25, align='edge')
# plt.bar(month_number, data['facecream'], label = 'Face Cream Sales Data', width=-0.25, align='edge')

# plt.title('Facewash & Face Cream Sales Data', family ='serif')
# plt.ylabel('Units Sold', family ='serif')
# plt.xlabel('Month Number', family ='serif')
# plt.tight_layout()
# plt.legend(loc = 'upper left')
# plt.grid(True,linewidth = 1, axis = 'both', linestyle = '--')
# plt.xticks(month_number)

# plt.show()


# Exercise 6: Read the total profit of each month and show it using the histogram to see the most common profit ranges

# profit_range = [150000, 175000, 200000, 225000, 250000, 300000, 350000]

# plt.hist(data['total_profit'], profit_range ,label = 'Profit Data', edgecolor = 'black')

# plt.xlabel('Profit range in dollar')
# plt.ylabel('Number of months')
# plt.legend(loc='upper left')
# plt.xticks(profit_range)
# plt.title('Profit data')

# plt.legend()
# plt.show()


# Exercise 8: Calculate total sale data for last year for each product and show it using a Pie chart
# Note: In Pie chart display Number of units sold per year for each product in percentage.

# labels = ['FaceCream', 'FaseWash', 'ToothPaste', 'Bathing soap', 'Shampoo', 'Moisturizer']
# salesData  = list(data.iloc[:, 1:7].sum())  # [34480, 18515, 69910, 114010, 25410, 18515]

# plt.axis('equal')
# plt.pie(salesData, labels= labels, autopct= '%1.1f%%')
# plt.legend(loc='upper right')
# plt.title('Sales data')
# plt.show()

# Exercise 9: Read Bathing soap facewash of all months and display it using the Subplot

monthList  = data['month_number'].tolist()
bathingsoap   = data['bathingsoap'].tolist()
faceWashSalesData   = data['facewash'].tolist()

figure, axes = plt.subplots(2)

axes[0].plot(monthList, bathingsoap, label = 'Bathing Soap', marker = 'o',  color='k')
axes[0].set_title("Sales data of  a Bathingsoap")
plt.legend()

axes[1].plot(monthList, faceWashSalesData, label = 'Face Wash', marker = 'o',  color='r')
axes[1].set_title('Sales data of  a Face Wash')

plt.tight_layout()
plt.legend()
plt.show()
