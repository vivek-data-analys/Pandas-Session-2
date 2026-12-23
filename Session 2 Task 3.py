import numpy as  np 
import pandas as  pd 


np.random.seed(42)

bill_id = np.arange(1001,1301)

bill_date = []

for i in range(300):
    d = np.random.randint(1,29)
    m = np.random.randint(1,4)

    date = f"{d:02d}/{m:02d}/2026"
    bill_date.append(date)

products = [
    "Rice",
    "Wheat",
    "Sugar",
    "Milk",
    "oil",
    "Tea",
    "Biscuits",
    "soap"
]

product = np.random.choice(products,size=300)

qty = np.random.randint(1,11,300)

unit_price = np.random.randint(10,501,300)

payment_mode = np.random.choice(["Cash","UPI","Card"],size=300)

kirana_df = pd.DataFrame({
    "Bil id": bill_id,
    "Bill Date": bill_date,
    "Product": product,
    "qty": qty,
    "unit price": unit_price,
    "payment mode":payment_mode
})

print(kirana_df)


kirana_df.to_csv("Kirana_Sales_csv",index=False)

Sales_df = pd.read_csv("Kirana_sales.csv")
print(Sales_df)



print('--------------------------------------------------------')
print("Head Kirana ")
print(kirana_df.head(5))

print('-------------------------------------------------------------')
print("tail Kirana")
print(kirana_df.tail(3))


print('--------------------------------------------------------')

print("Kirana Describe")
print(kirana_df.describe())


print('--------------------------------------------------------')

print("Kirana Info")
print(kirana_df.info())



print(Sales_df.shape)

print('--------------------------------------------------------')


kirana_df.to_excel("Kirana_sales.xlsx",index=False)


check_df = pd.read_excel("kirana_sales.xlsx")
print(check_df)

print(check_df.shape == Sales_df.shape)