
import pandas as pd

data = pd.read_csv("Automobile_data.csv")


# Exercise 1: From the given dataset print the first and last five rows

print(data.head(1))
print(data.tail(5))
print()

# Exercise 2: Clean the dataset and update the CSV file
# Replace all column values which contain ?, n.a, or NaN.

data = data.dropna()

data.to_csv("Automobile_data.csv", index=False)

# Exercise 3: Find the most expensive car company name
# Print most expensive car’s company name and price.

expensive_car = data[['company','price']][data.price==data['price'].max()]
print(expensive_car)
print()

# Exercise 4: Print All Toyota Cars details
# Expected Output:

toyota_cars = data[data['company'] == 'toyota']
print(toyota_cars)
print()

# or....

car_manufactures = data.groupby('company')
totyota_cars = car_manufactures.get_group('toyota')
print(toyota_cars)
print()


# Exercise 5: Count total cars per company
# Expected Outcome:

# Python Pandas count total cars per company

car_count = data['company'].value_counts(ascending=False)
print(car_count)
print()


# Exercise 6: Find each company’s Higesht price car

car_manufacturers = data.groupby('company')
price_data = car_manufacturers['price'].sum()
print(price_data)
print()


# Exercise 7: Find the average mileage of each car making company

car_manufacturers = data.groupby('company')
avg_milage = car_manufacturers['average-mileage'].mean().round(2)
print(avg_milage)
print()


# Exercise 8: Sort all cars by Price column

price_col = data.sort_values(by=['price'], ascending=False).head(5)
print(price_col)
print()


# Exercise 9: Concatenate two data frames using the following conditions
# Create two data frames using the following two dictionaries.

GermanCars = {'Company': ['Ford', 'Mercedes', 'BMV', 'Audi'], 'Price': [23845, 171995, 135925 , 71400]}
japaneseCars = {'Company': ['Toyota', 'Honda', 'Nissan', 'Mitsubishi '], 'Price': [29995, 23600, 61500 , 58900]}

german_car_df = pd.DataFrame(GermanCars)
japanese_car_df = pd.DataFrame(japaneseCars)

cars_df = pd.concat([german_car_df, japanese_car_df], keys=['German','Japan'])
print(cars_df)
print()


# Exercise 10: Merge two data frames using the following condition
# Create two data frames using the following two Dicts, Merge two data frames, and append the second data frame as a new column to the first data frame.

Car_Price = {'Company': ['Toyota', 'Honda', 'BMV', 'Audi'], 'Price': [23845, 17995, 135925 , 71400]}
car_Horsepower = {'Company': ['Toyota', 'Honda', 'BMV', 'Audi'], 'horsepower': [141, 80, 182 , 160]}

car_price_df = pd.DataFrame(Car_Price)
car_horsepower_df = pd.DataFrame(car_Horsepower)

cars_df = pd.merge(car_price_df, car_horsepower_df, on='Company')
print(cars_df)