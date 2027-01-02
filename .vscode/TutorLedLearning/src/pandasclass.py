import pandas as pd

df = pd.DataFrame(pd.read_csv('EmployeeRawData.csv'))
#print(df.to_string())

mystring = df.to_string()
#print(mystring)
# print(mystring.capitalize())
# print(mystring.upper())
# print(mystring.lstrip)
#list3=mystring.split(" ")
#print(type(list3))
#print(list3[115:130])
mystring = mystring.capitalize()
print(mystring)