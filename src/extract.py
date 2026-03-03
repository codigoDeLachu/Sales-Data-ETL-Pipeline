import pandas as pd
from pathlib import Path

def extract_online_retail_ii_excel():
    #Variable for root path of the project
    project_root_path = Path(__file__).parent.parent

    #Read both sheets
    dict_of_df = pd.read_excel(project_root_path / "data" / "raw" / "online_retail_II.xlsx", sheet_name= None) 

    #Save them as single DataFrame
    df_concat = pd.concat(list(dict_of_df.values()), ignore_index= True)

    #Return df
    return df_concat

