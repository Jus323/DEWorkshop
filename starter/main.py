"""
HDB Data Engineering Workshop for Students (v3)
Starter script. Fill in every "TODO", then run it with:   python main.py

MY ASSUMPTIONS (write any assumptions you make here, one per line):
-
-
"""

import glob
import os

import pandas as pd

DATA_FOLDER = "data"
OUTPUT_FOLDER = "output"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)  # create the output/ folder if it does not exist yet

files = sorted(glob.glob(os.path.join(DATA_FOLDER, "*.csv")))
print("CSV files found:", files)


# =============================================================================
# PART 0 - Explore the data
# =============================================================================
# TODO 0.1: For each file in `files`, load it with pd.read_csv and print
#           how many rows and columns it has (df.shape) and its column names (df.columns).

# TODO 0.2: Which column appears in some files but not in others?
#           Answer:

# TODO 0.3: Print the first 5 rows of one file (df.head()).
#           In your own words, what does one row mean?
#           Answer:


# =============================================================================
# PART A1 - Load and combine
# =============================================================================
# TODO A1.1: Load every file into a list of DataFrames, then combine them into
#            ONE DataFrame called df with pd.concat(..., ignore_index=True).
df = None  # replace None with your code

# remaining_lease only exists in some files. We calculate our own remaining
# lease in Part A3, so we remove this column here.
df = df.drop(columns=["remaining_lease"], errors="ignore")

# TODO A1.2: Keep only the rows where month is from "2012-01" to "2017-12" (both included).
#            Tip: month is text like "2015-06", so df["month"] >= "2012-01" works.

raw = df.copy()  # keep a copy of the combined data BEFORE cleaning
print("Raw rows:", len(raw))


# =============================================================================
# PART A2 - Clean the data and reject bad rows
# =============================================================================
# Step 1: flat_model is written in different cases in different years
#         (e.g. "IMPROVED" and "Improved"). Make it all upper case so they match.
# TODO A2.1: convert df["flat_model"] to upper case (hint: .str.upper())

# Step 2: The 2012 rows (January to December 2012) are our official list of allowed values.
data_2012 = df[df["month"].str.startswith("2012")]
allowed_towns = data_2012["town"].unique()
# TODO A2.2: build allowed_flat_types and allowed_flat_models in the same way.

# Step 3: Check every row. We write the reason for rejecting a row into a new column.
df["quarantine_reason"] = ""  # empty text means "this row is OK"

bad_town = ~df["town"].isin(allowed_towns)  # True where the town is NOT in the allowed list
df.loc[bad_town, "quarantine_reason"] += "invalid town; "

# TODO A2.3: do the same check for flat_type and flat_model.

# Step 4: Duplicates are rows that are exact copies of an earlier row.
# TODO A2.4: use df.duplicated() to find them and add the reason "duplicate; "

# Step 5: Split the rows into two groups.
# TODO A2.5: rejected = rows where quarantine_reason is NOT ""   (add .copy() at the end)
#            cleaned  = rows where quarantine_reason is ""       (add .copy() at the end)
rejected = None  # replace None with your code
cleaned = None  # replace None with your code

# Check: every raw row should be in exactly one of the two groups.
print("Raw:", len(raw), "| Cleaned:", len(cleaned), "| Rejected:", len(rejected))


# =============================================================================
# PART A3 - Remaining lease
# =============================================================================
# Every HDB lease is 99 years and starts on 1 January of lease_commence_date.
# We want the number of whole years left on 1 January 2027.
# Example: commenced 1990 -> lease ends 1 Jan 2089 -> 2089 - 2027 = 62 years left.
# TODO A3: add a column cleaned["remaining_lease_years"]


# =============================================================================
# PART B - Save your results
# =============================================================================
# TODO B: save cleaned and rejected into the output/ folder, for example:
#         cleaned.to_csv(os.path.join(OUTPUT_FOLDER, "cleaned.csv"), index=False)


# =============================================================================
# CHALLENGE (optional) - only after Parts 0 to C are done. See the workshop guide.
# =============================================================================


# =============================================================================
# PART C - Explain your thinking (answer here as comments, or in README.md)
# =============================================================================
# C1. How many rows did you reject, and what was the most common reason?
#     Why do you think data like this appears?
#     Answer:
#
# C2. Why did we change flat_model to upper case before checking it?
#     What would have happened if we had not?
#     Answer:
#
# C3. Pick one row from your cleaned data. Explain, step by step,
#     how its remaining_lease_years was calculated.
#     Answer:
#
# C4. What could go wrong for the Data Science Team if they used the data without cleaning it?
#     Answer:
#
# C5. Did you use an AI assistant? If yes, what did you use it for, and what did
#     you check or change yourself? (If not, write "No AI used".)
#     Answer:
