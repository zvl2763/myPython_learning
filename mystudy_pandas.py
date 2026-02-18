from tkinter import*
from tkinter import ttk
import tkinter as tk
from openpyxl import load_workbook,Workbook
import pandas as pd
# YOU TUBE
# https://www.youtube.com/watch?v=WYVoy93DbQU&list=PLhYwvEFbZNXXeU4M37umOwNEWBMvFoBXd&index=6
def find_key(dictionary,value):
    for key,val in dictionary.items():
        if val == value:
            return(key)
    return None
def pd_inexcel_row_col():    #updating an item in a row
    df = pd.read_excel("faculty_data.xlsx",engine = "openpyxl")
    df.loc[df["nick-name"]=="NIVI","position"]="AsP" #item
    df.to_excel("faculty_data.xlsx",index=False,engine = "openpyxl")
def pd_inexcel_row_del():    #delete a row
    df = pd.read_excel("faculty_data.xlsx",engine = "openpyxl")
    df = df[df["emp_code"] != 1008]  #row
    df.to_excel("faculty_data.xlsx",index=False,engine = "openpyxl")
#--------------------
import pandas as pd
df = pd.DataFrame()
print(df)
lst = ['Name','Age','Score']
df = pd.DataFrame(lst)
print(df)
#--------------------
import pandas as pd
import numpy as ny
ser = pd.Series([],dtype=object)
data = ny.array['A','a','B',"b",'C','c']
ser = pd.Series
print(ser)
#--------------------
import pandas as pd  #pandas Series
print(pd.__version__)
a = [10,12,13,4,123,980]
m = pd.Series(a)
print(m)
m = pd.Series(a, index=['a','b','c','d','e','f'])
print(m)
a = {"day1":'Monday',"day2":'Tuesday',"day3":'Wenesday',"day4":'Sunday',}
m = pd.Series(a, index = ["day1","day3"])
print(m)
#--------------------
import pandas as pd  #pandas DataFrame
print(pd.__version__)
d = {
        "People" : ['Eli','Nivi','Chino','Anjana'],
        "Status" : [14,3,22,20]
    }
m = pd.DataFrame(d)
print(m)
print(m.loc[0])
print(m.loc[[0,1]])
m = pd.DataFrame(d,index = ["day1","day2","day3","day4"])
print(m)
print(m.loc["day2"])
print(m.loc[["day2","day4"]])
#--------------------
import pandas as pd
dfcsv = pd.read_csv('Book1.csv') #csv file in pandas
print(dfcsv)
print(dfcsv.to_string()) #show all data
print(dfcsv.head(3))
print(dfcsv.tail(2))
print(dfcsv.info())
#--------------------
import pandas as pd  # excel file reading
df = pd.read_excel("Book2.xlsx",sheet_name= 'CE', engine = "openpyxl")
print(df)
print(df.head())
df = pd.read_excel("Book2.xlsx",sheet_name= 'ME',skiprows=4, usecols='C:G', engine = "openpyxl")
print(df.head())
print()
print(df.tail(3))
print()
#--------------------
import pandas as pd   #adding data frames and writing to excel file
df = pd.read_excel("Book2.xlsx",sheet_name= 'CE', engine = "openpyxl")
new_rows = pd.DataFrame([{'emp_code':2007,'dept':'ME','faculty_name':'AP4','nick_name':'Ezri','position':'AP'},
                         {'emp_code':2008,'dept':'ME','faculty_name':'AP5','nick_name':'Ezer','position':'AP'},
                         {'emp_code':2009,'dept':'ME','faculty_name':'AP6','nick_name':'Zadie','position':'AP'},
                        ])
df = pd.concat([df,new_rows],ignore_index=True)
print(df.head(12))
df.to_excel("Book2.xlsx",sheet_name='CE', index=False, engine="openpyxl")
#--------------------
#updating an item in a row
df = pd.read_excel("faculty_data.xlsx",engine = "openpyxl")
df.loc[df["nick-name"]=="NIVI","position"]="AsP" #item
df.to_excel("faculty_data.xlsx",index=False,engine = "openpyxl")
#delete a row
df = pd.read_excel("faculty_data.xlsx",engine = "openpyxl")
df = df[df["emp_code"] != 1008]  #row
df.to_excel("faculty_data.xlsx",index=False,engine = "openpyxl")
#--------------------
import pandas as pd   #create data frame and write to excel file
file_path = "D:\\Python\\faculty.xlsx"
data = {
        'emp_code':[1001,1002,1003],
        'depy':['CE','CE','CE'],
        'faculty_post':['AP1','AP2','AP3'],
        'nick_name':['Eli','Nivi','Rosa'],
        'position':['Lecture','Lecture','Professor']
        }
df = pd.DataFrame(data)
df.to_excel(file_path,sheet_name='CE',index=False,engine="openpyxl")
#--------------------
import pandas as pd   #filter and sort excel data
df = pd.read_excel("Book2.xlsx",engine = "openpyxl")
print("Original data")
print(df.to_string(index=False))
f_df = df[df["emp_code"] >= 2000]
print("\n Filtered data")
print(f_df.to_string(index=False))
sort_df = df.sort_values(by="nick_name",ascending = True)
print("\n Sorted data")
print(sort_df.to_string(index=False))
#--------------------
import pandas as pd   #filter and sort excel data
df = pd.read_excel("Book2.xlsx",sheet_name="CE",engine = "openpyxl")
glst = df.groupby('position')['emp_code'].mean().reset_index()
gmlst = df.groupby('faculty_name')['emp_code'].mean().reset_index()
print(f'Group by faculty name \n')
print(gmlst.to_string(index=False))
print(glst)
gc = df['position'].value_counts()
for positions,count in gc.items():
    print(f"Faculty {positions} : {count} number")
#--------------------
import pandas as pd   #using fillna, dropna, interpolate
df = pd.read_excel("Book2.xlsx",sheet_name="CE",engine = "openpyxl")
print(df)
df_fill = df.fillna({"emp_code":0,"dept":"Unknown","position":"AP"})
df_drop = df.dropna()
df_drop["dept"]
df["emp_code"] = df["emp_code"].interpolate
#--------------------
import pandas as pd   #using query
df = pd.read_excel("Book2.xlsx",sheet_name="CE",engine = "openpyxl")
df_ap4 = df.query('faculty_name == "AP4" and position == "AP"')
print('\n',df_ap4.to_string(index=False))
df_me = df.query("dept == 'ME'")
print('ME faculty \n',df_me.to_string(index=False))
df_me_lst = df.query("emp_code > 2000")[["dept","nick_name","position"]]
print('ME faculty \n',df_me_lst.to_string(index=False))
#--------------------
import pandas as pd   #using eval()
df = pd.read_excel("Book3.xlsx",sheet_name="CE",engine = "openpyxl")
print('Original \n',df.to_string(index=False))
df.eval("Total=Mal+Maths+Physics+Chem+Eng",inplace=True)
print('Total \n',df.to_string(index=False))
df.eval("Average=Total/5",inplace=True)
print('Average \n',df.to_string(index=False))
df_hon = df.eval("Average > 66")
print('Honors \n',df[df_hon].to_string(index=False))
#--------------------==--------------------------------