import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from us_state_abbrev import *

#Functions
def print_columns():
    print("\n ----- Dataframe Columns ----- ")
    for df_name, df in {'cases': cases_df, 'deaths': deaths_df, 'census': census_df}.items():
        print(f"{df_name} columns: {list(df.columns)}")

def print_county(county_name):
    print("\n ----- County Counts ----- ")
    print(f"{county_name} cases: ", (cases_df["County Name"] == county_name).sum())
    print(f"{county_name} deaths: ", (cases_df["County Name"] == county_name).sum())

def print_row_counts():
    print("\n ----- Row Counts ----- ")
    print("Cases:\n", cases_df.count())
    print("Deaths:\n", deaths_df.count())
    print("Join:\n", join_df.count())

def print_df_heads():
    print("\n ----- Dataframe Heads ----- ")
    print("\nCases Frame:", cases_df.head(), sep='\n')
    print("\nDeaths Frame:", deaths_df.head(), sep='\n')
    print("\nCensus Frame:", census_df.head(), sep='\n')
    print("\nJoin Frame:", join_df.head(), sep='\n')

if __name__ == "__main__":
    #Define files
    DATA_DIR = "Data/" #data folder
    CENSUS = DATA_DIR + "acs2017_county_data.csv"
    CASES = DATA_DIR + "covid_confirmed_usafacts.csv"
    DEATHS = DATA_DIR + "covid_deaths_usafacts.csv"

    #Define columns to load
    census_cols = ["County", "State", "TotalPop", "IncomePerCap", "Poverty", "Unemployment"]
    cases_cols = ["County Name", "State", "2023-07-23"]
    deaths_cols = ["County Name", "State", "2023-07-23"]

    #Open files
    census_df = pd.read_csv(CENSUS, usecols=census_cols)  
    cases_df = pd.read_csv(CASES, usecols=cases_cols)     
    deaths_df = pd.read_csv(DEATHS, usecols=deaths_cols)  

    #Clean county names
    cases_df["County Name"] = cases_df["County Name"].str.strip()
    deaths_df["County Name"] = deaths_df["County Name"].str.strip()

    #Drop unneeded records
    cases_df = cases_df[cases_df["County Name"] != "Statewide Unallocated"]
    deaths_df = deaths_df[deaths_df["County Name"] != "Statewide Unallocated"]

    #Map state abbreviations to their full name
    cases_df["State"] = cases_df["State"].map(abbrev_to_us_state)
    deaths_df["State"] = deaths_df["State"].map(abbrev_to_us_state)

    #Make matching key columns
    cases_df["key"] = cases_df["County Name"].str.strip() + cases_df["State"].str.strip()
    deaths_df["key"] = deaths_df["County Name"].str.strip() + deaths_df["State"].str.strip()
    census_df["key"] = census_df["County"].str.strip() + census_df["State"].str.strip()

    #Set index
    cases_df.set_index("key", inplace=True)
    deaths_df.set_index("key", inplace=True)
    census_df.set_index("key", inplace=True)

    #Change Columns
    cases_df.rename(columns={"2023-07-23": "Cases"}, inplace=True)
    deaths_df.rename(columns={"2023-07-23": "Deaths"}, inplace=True)
    deaths_df.rename(columns={" County Name": "County Name"}, inplace=True)

    #Drop Unneeded columns and Join Dataframes
    cases_df_clean = cases_df.drop(columns=['County Name', 'State'])
    census_df_clean = census_df.drop(columns=['County', 'State'])
    join_df = deaths_df.join([cases_df_clean, census_df_clean], how='inner')

    #New Columns
    join_df["CasesPerCap"] = join_df["Cases"] / join_df["TotalPop"]
    join_df["DeathsPerCap"] = join_df["Deaths"] / join_df["TotalPop"]

    #Create Correlation Matrix
    correlation_matrix = join_df.corr(numeric_only=True)

    #Create a heatmap
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)

    plt.title('Correlation Matrix Heatmap')
    plt.show()



    # Test Functions
    # print_columns()
    # print_county("Washington County")
    # print_row_counts()
    # print_df_heads()
    # print(correlation_matrix)
