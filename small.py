import pandas as pd   #adding data frames and writing to excel file
df = pd.read_excel("Book2.xlsx",sheet_name= 'CE', engine = "openpyxl")
new_rows = pd.DataFrame([{'emp_code':2007,'dept':'ME','faculty_name':'AP4','nick_name':'Ezri','position':'AP'},
                         {'emp_code':2008,'dept':'ME','faculty_name':'AP5','nick_name':'Ezer','position':'AP'},
                         {'emp_code':2009,'dept':'ME','faculty_name':'AP6','nick_name':'Zadie','position':'AP'},
                        ])
df = pd.concat([df,new_rows],ignore_index=True)
print(df.head(12))
df.to_excel("Book2.xlsx",sheet_name='CE', index=False, engine="openpyxl")
