# renaming and combining

# %%

import pandas as pd

revs = pd.read_csv("winemag-data-130k-v2.csv", index_col=0)
canadian_yt = pd.read_csv("./archive/CAvideos.csv")
british_yt = pd.read_csv("./archive/GBvideos.csv")

revs.rename(columns={"points": "score"})
revs.rename(index={0: "row1", 1: "row2"})
revs.rename_axis("wines", axis="rows").rename_axis(
    "fiels", axis="columns"
)  # renaming the row index

cm_data = pd.concat([canadian_yt, british_yt])
# cm_data = pd.concat([canadian_yt, british_yt], ignore_index=True) use ignore index to reset duplicate index
cm_data.shape


left = canadian_yt.set_index(["title", "trending_date"])
right = british_yt.set_index(["title", "trending_date"])

left.join(right, lsuffix="_CAN", rsuffix="_UK")


# Both tables include references to a MeetID, a unique key for each meet (competition) included in the database. Using this, generate a dataset combining the two tables into one
"""
powerlifting_meets = pd.read_csv("../input/powerlifting-database/meets.csv")
powerlifting_competitors = pd.read_csv("../input/powerlifting-database/openpowerlifting.csv")
powerlifting_combined =  powerlifting_meets.set_index("MeetID").join(powerlifting_competitors.set_index("MeetID"))
"""


# %%
