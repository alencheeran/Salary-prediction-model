import pandas as pd


data = pd.read_csv("c:/Users/cbijo/project/8cleaned_job_description.csv")
print(data.columns.tolist())


print("Columns before:\n", data.columns)

data = data.drop([
    'longitude',
    'latitude',
    'Job Posting Date',
    'Contact',
    'Contact Person',
    'Responsibilities',
    'Company Profile',
    'Job Description',
    'Job Portal',
    'Benefits'
    'Company Size'
    'location'
], axis=1, errors='ignore')
  

print("\nColumns after:\n", data.columns)


data.to_csv("2cleaned_job_description.csv", index=False)
print("\nCleaned dataset saved as '8cleaned_job_description.csv'")
