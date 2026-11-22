# data types and missing values

# %%

import pandas as pd

revs = pd.read_csv("winemag-data-130k-v2.csv", index_col=0)
# just write the above in the .py file and add this under a cell using "#%%" and you can run all the code in the interactice shell (.ipynb)


revs.dtypes  # gives type of each col in the DataFrame
revs["col_name"].dtype  # gives data type of that col
revs["col_name"].astype(
    "datatype"
)  # this will change the type, save using -> revs['col_name'] = revs["col_name"].astype("datatype")

revs.price.astype(
    "int64"
)  # throws an error as there is a NaN value in the col, first remove all the NaN vals then convert

revs[pd.isnull(revs.country)]  # all NaN values
revs[pd.notnull(revs.country)]  # all values excluding NaN

revs.country.fillna("unknown")  # replace all the NaN values
revs["country"] = (
    revs["country"].ffill().bfill()
)  # replace all the NaN values. ffill works downwards, bfill works upward

# seach the text and it's count
revs["designation"].value_counts()[
    lambda x: x.index.str.contains("Pedernal", case=False)
]

# all rows having designation 1 time (count == 1)
revs[revs.groupby("designation")["designation"].transform("count") == 1]

# bulk replace values with particular condition, here, all the val occuring once are replaced with name "Rare"
# revs.loc[
#     revs.groupby("designation")["designation"].transform("count") == 1, "designation"
# ] = "Rare"


# %%
