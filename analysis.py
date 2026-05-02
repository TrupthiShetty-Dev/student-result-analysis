import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Trupthi\Data Analytics\student.csv")
print(df)
print(df[['Name','Math score']])
print(df.head)
#total and percentage
df['Total']=df['Math score']+df['Science score']+df['English score']
df['Percentage']=df['Total']/3
print("\n With Total & Percentage:")
print(df)
topper=df.loc[df['Total'].idxmax()]
print("\nTopper:")
print(topper)
topper_name = df.loc[df['Total'].idxmax(), 'Name']

print("Topper:", topper_name)

#Top 3

top=df.sort_values(by='Total',ascending=False).head(3)
print("Top3:")
print(top['Name'])

def get_Grade(Percentage):
    if Percentage>=90:
        return 'A'
    elif Percentage>=70:
        return'B'
    elif Percentage>=50:
        return'C'
    else:
        return 'F'
df['Grade']=df['Percentage'].apply(get_Grade)
print(df[['Name','Percentage','Grade']])


plt.figure()         
df.set_index('Name')[['Math score','Science score','English score']].plot(kind='bar')
plt.title("Student marks distribution")
plt.ylabel("Marks")
plt.show()     

plt.figure()
plt.hist(df['Math score'])
plt.title("Math score distribution")
plt.show()

plt.figure()
df[['Math score','Science score','English score']].mean().plot(kind='pie', autopct='%1.1f%%')
plt.title("Average Subject Distribution")
plt.show()

plt.figure()
df['Grade'].value_counts().plot(kind='bar')
plt.title("Grade Distribution")
plt.show()

plt.figure()
df[['Math score','Science score','English score']].plot(kind='line')
plt.show()

print("\nFinal Result:")
print(df[['Name','Total','Percentage','Grade']])
