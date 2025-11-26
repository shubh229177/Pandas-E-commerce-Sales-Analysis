import pandas as pd

data = [
    {'order_id': 101, 'product': 'Wireless Mouse', 'category': 'Electronics', 'price': 599, 'quantity': 2, 'order_date': '2024-01-12', 'city': 'Delhi', 'rating': 4.3},
    {'order_id': 102, 'product': 'Keyboard', 'category': 'Electronics', 'price': 899, 'quantity': 1, 'order_date': '2024-01-15', 'city': 'Mumbai', 'rating': 4.0},
    {'order_id': 103, 'product': 'Cotton T-shirt', 'category': 'Fashion', 'price': 499, 'quantity': 3, 'order_date': '2024-02-01', 'city': 'Bangalore', 'rating': 4.2},
    {'order_id': 104, 'product': 'Sports Shoes', 'category': 'Fashion', 'price': 1999, 'quantity': 1, 'order_date': '2024-02-04', 'city': 'Delhi', 'rating': 4.5},
    {'order_id': 105, 'product': 'Coffee Mug', 'category': 'Home', 'price': 299, 'quantity': 4, 'order_date': '2024-02-05', 'city': 'Pune', 'rating': 4.1},
    {'order_id': 106, 'product': 'Water Bottle', 'category': 'Home', 'price': 399, 'quantity': 2, 'order_date': '2024-02-09', 'city': 'Hyderabad', 'rating': 3.9},
    {'order_id': 107, 'product': 'Smartwatch', 'category': 'Electronics', 'price': 3499, 'quantity': 1, 'order_date': '2024-02-14', 'city': 'Delhi', 'rating': 4.6},
    {'order_id': 108, 'product': 'Backpack', 'category': 'Fashion', 'price': 1299, 'quantity': 1, 'order_date': '2024-02-20', 'city': 'Chennai', 'rating': 4.0},
    {'order_id': 109, 'product': 'Notebook', 'category': 'Stationery', 'price': 99, 'quantity': 5, 'order_date': '2024-02-22', 'city': 'Mumbai', 'rating': 3.8},
    {'order_id': 110, 'product': 'Gaming Headset', 'category': 'Electronics', 'price': 2499, 'quantity': 1, 'order_date': '2024-02-25', 'city': 'Bangalore', 'rating': 4.4},
    {'order_id': 111, 'product': 'Pillow', 'category': 'Home', 'price': 699, 'quantity': 2, 'order_date': '2024-03-01', 'city': 'Delhi', 'rating': 4.2},
    {'order_id': 112, 'product': 'Photo Frame', 'category': 'Home', 'price': 349, 'quantity': 1, 'order_date': '2024-03-02', 'city': 'Pune', 'rating': 4.0},
    {'order_id': 113, 'product': 'Socks Pack', 'category': 'Fashion', 'price': 199, 'quantity': 3, 'order_date': '2024-03-10', 'city': 'Mumbai', 'rating': 3.9},
    {'order_id': 114, 'product': 'Desk Lamp', 'category': 'Home', 'price': 899, 'quantity': 1, 'order_date': '2024-03-11', 'city': 'Hyderabad', 'rating': 4.3},
    {'order_id': 115, 'product': 'HDMI Cable', 'category': 'Electronics', 'price': 299, 'quantity': 2, 'order_date': '2024-03-15', 'city': 'Bangalore', 'rating': 4.1},
    {'order_id': 116, 'product': 'Jeans', 'category': 'Fashion', 'price': 1499, 'quantity': 1, 'order_date': '2024-03-19', 'city': 'Delhi', 'rating': 4.4},
    {'order_id': 117, 'product': 'Mobile Cover', 'category': 'Accessories', 'price': 199, 'quantity': 2, 'order_date': '2024-03-20', 'city': 'Pune', 'rating': 4.0},
    {'order_id': 118, 'product': 'Charger Cable', 'category': 'Electronics', 'price': 399, 'quantity': 1, 'order_date': '2024-03-22', 'city': 'Mumbai', 'rating': 3.7},
    {'order_id': 119, 'product': 'Diary', 'category': 'Stationery', 'price': 149, 'quantity': 3, 'order_date': '2024-03-25', 'city': 'Chennai', 'rating': 4.1},
        {'order_id': 120, 'product': 'Office Chair', 'category': 'Home', 'price': 4999, 'quantity': 1, 'order_date': '2024-03-30', 'city': 'Delhi', 'rating': 4.7},
        {'order_id': 121, 'product': 'Monitor', 'category': 'Electronics', 'price': 1599, 'quantity': 1, 'order_date': '2024-04-02', 'city': 'Bangalore', 'rating': 4.2},
        {'order_id': 122, 'product': 'Tablet', 'category': 'Electronics', 'price': None, 'quantity': 1, 'order_date': '2024-04-05', 'city': 'Delhi', 'rating': 4.5},
        {'order_id': 123, 'product': 'Graphic T-shirt', 'category': 'Fashion', 'price': 799, 'quantity': None, 'order_date': '2024-04-10', 'city': 'Mumbai', 'rating': 4.0},
        {'order_id': 124, 'product': 'Wall Clock', 'category': 'Home', 'price': 599, 'quantity': 1, 'order_date': None, 'city': 'Pune', 'rating': 4.1},
        {'order_id': 125, 'product': 'Bluetooth Speaker', 'category': None, 'price': 1299, 'quantity': 1, 'order_date': '2024-04-15', 'city': 'Hyderabad', 'rating': 4.3}
    ]


df = pd.DataFrame(data)
print(df)

# print first 5 rows
print ('first 5 rows :')
print(df.head(5))

#  find column list 
print('coulumn list : ')
print(df.columns)

# Filter teh delhi rows
print('Filtring the Delhi rows :')
Delhi_rows = df[df['city'] == 'Delhi'] 

print(Delhi_rows)

# Filtering the  Electronics prodect 
print('Filtering the Electronics products :')
Electronics_products = df[df['category']== 'Electronics']
print(Electronics_products)

#Print Highest price product
print('Highest price product :')
Highest_price_product = df[df['price'] == df['price'].max()]
print(Highest_price_product)

#print lowest rating product
print('Lowest rating product :')
lowest_rating_product = df[df['rating'] == df['rating'].min()]
print(lowest_rating_product)

# create a new column total_amount = price * quantity
print('DataFrame with total_amount column :')
df['total_amount'] = df['price'] * df['quantity']
print(df)

# filter the product (price > 1000)
print('Products with price greater than 1000 :')
high_price_product = df[df['price'] > 1000]
print(high_price_product)

# find product with rating of 4.3+
print('Products with rating 4.3 and above :')
high_rating_product = df[df['rating'] >= 4.3]
print(high_rating_product)

# sort the price in descending order\
print('Products sorted by price in descending order :')
sorted_by_price = df.sort_values('price',ascending=False)
print(sorted_by_price)

# sorting by rating 
print('Products sorted by rating in descending order :')
sorted_by_rating = df.sort_values('rating', ascending=False)
print(sorted_by_rating)

# Group by (city wise total sales)

print('City wise total sales :')
city_wise_sales = df.groupby('city')['total_amount'].sum().reset_index()
print(city_wise_sales)
# category wise total sales
print('Category wise total sales :')
category_wise_sales = df.groupby('category')['total_amount'].sum().reset_index()
print(category_wise_sales)   

# month wise total sales
print('Month wise total sales :')
month_wise_sales = df.groupby('order_date')['total_amount'].sum().reset_index()
print(month_wise_sales)

# missing values
#fill mising product with unknown
print('Filling missing product names with "Unknown" :')
filling_missing_product = df['product'].fillna('Unknown')
print(filling_missing_product)
 # fill missing price with mean price
print('Filling missing prices with mean price :')
mean_price = df['price'].mean()
filling_missing_price = df['price'].fillna(mean_price)
print(filling_missing_price)

# find top 3 categories by hightest total sales

print('Top 3 categories by highest total sales :')
top_3_categories = category_wise_sales.sort_values('total_amount',ascending=False).head(3)
print(top_3_categories)

# convert order_date to date time format 
print('Converting order_date to datetime format :')
convrted_order_date = pd.to_datetime(df['order_date'], errors='coerce')
print(convrted_order_date)

# print extract month column
print('Extracting month from order_date :')
extracted_month = convrted_order_date.dt.month
print(extracted_month)


