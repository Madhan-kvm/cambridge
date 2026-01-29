import pandas as pd

file_name='student_result.xlsx'
df=pd.read_excel(file_name)

df['total']=0.0
df['average']=0.0
df['percentage']=0.0
df['grade']=""
df['result']=""

for index, row in df.iterrows():
    total=row['maths']+row['science']+row['social']+row['physics']
    average=total/4
    percentage=(total/400)*100

    if any(row[sub]<39 for sub in['maths','science','social','physics']):
        result="FAIL"
        grade='F'
    else:
        result="PASS"

        if percentage>=90:
            grade="A"
        elif percentage>=70:
            grade="B"
        elif percentage>=50:
            grade="C"
        else:
            grade="D"

    df.at[index,'total']=total
    df.at[index,'average']=average
    df.at[index,'percentage']=percentage
    df.at[index,'grade']=grade
    df.at[index,'result']=result

df.to_excel(file_name,index=False)
print("student result uploded successfully!")
    

