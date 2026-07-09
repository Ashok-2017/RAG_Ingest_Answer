import pandas as pd
data = {
   'Name': ["Ashok", "Rohila","Vikram"],
   'Age': [25,20,5],
   'City': ['Bangalore', 'Hyderabad', 'ongole']
}

df = pd.DataFrame(data)

print(df)

print(type(df))

