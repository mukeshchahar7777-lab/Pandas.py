import pandas as pd
import numpy as np

#print("hendle  dataset like..cmd data ")

data = pd.DataFrame({"emp_id":["a","b","c","d"],"name":["mukesh","vikas","akash","yash"],"age":[26,27,30,54],"city":["agra","mathura","jaipur","delhi"],"salary":[500,200,300,400],"depart":["it","aiml","hr","sales"]})

#data2 = pd.DataFrame({"emp_id":["e","f","g","h"],"surname": ["chahar","jaat","surajmal","ram"]})


#data.to_csv("output.csv")
#data.to_excel("output_excel")

# data.read_excel("file name : path name")
# data.read_csv("file name : path name")

print(data)
#print()
#print(data2)
#copy_file=data.copy())
#print(copyfile)
#print(data.head())
#print(data.tail())
#print(data.sample())


#print("step1: undsrstan dataframe ")

#print(data.info())
#print(data.describe())
#print(data.isnull().sum())
#print(data.duplicate("emp_id").sum())

#print("Opreation on DataFrame ")

#print(data.drop())         #one row drop

#print(data.drop("column name")) 
#print(data.dropna())
#print("\nhanding data....")

#print("null velue drop")

#print(data.replace(np.nan,"wating"))
#print(data.fillna("wating record"))

#print("particular area fill ")
#a= data["name"]=data["name"].replace(np.nan,200)
#print(a)

#print("\nparticular coloum select key")



#print(" matrix operation with numpy")


#print(data["age"].mean())
#print(data["salary"].max())
#print(data["age"].min())
#print(data["salary"].std())

#print(" compare metod............")

#print(data.compere(data2))
# print(pd.join(data,data2))

#print(pd.marge(data,data2,how="left"))
#print(pd.concat([data,data2]))

#a= pd.merge(data,data2,on="emp_id")
#print(a)

#print(data.groupby())










