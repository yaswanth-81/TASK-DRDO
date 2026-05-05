import pandas as pd
import numpy as np

# ------------------ LOAD FILES ------------------
df1 = pd.read_excel("students_sem1.xlsx")
df2 = pd.read_excel("students_sem2.xlsx")

print("\n========== 1. COLUMN ANALYSIS ==========")

cols1, cols2 = set(df1.columns), set(df2.columns)

# Added columns
added_cols = cols2 - cols1
if added_cols:
    print("\n🆕 Added Columns:")
    for col in added_cols:
        print(f"\n{col}:\n{df2[col].head()}")
else:
    print("\nNo columns added")

# Removed columns
removed_cols = cols1 - cols2
if removed_cols:
    print("\n❌ Removed Columns:")
    for col in removed_cols:
        print(f"\n{col}:\n{df1[col].head()}")
else:
    print("\nNo columns removed")

# ------------------ SCHEMA CHANGES ------------------
print("\n========== 2. SCHEMA CHANGES ==========")

common_cols = list(cols1 & cols2)

schema_changed = False
for col in common_cols:
    if df1[col].dtype != df2[col].dtype:
        print(f"🔄 Type Change: {col} → {df1[col].dtype} → {df2[col].dtype}")
        schema_changed = True

if not schema_changed:
    print("No datatype changes")

# ------------------ DUPLICATES ------------------
print("\n========== 3. DUPLICATE / IDENTITY ==========")

dup1 = df1[df1.duplicated(keep=False)]
dup2 = df2[df2.duplicated(keep=False)]

if not dup1.empty:
    print("\n🔁 Duplicates in Sheet1:")
    print(dup1)
else:
    print("\nNo duplicates in Sheet1")

if not dup2.empty:
    print("\n🔁 Duplicates in Sheet2:")
    print(dup2)
else:
    print("\nNo duplicates in Sheet2")

# ------------------ SET INDEX ------------------
df1 = df1.drop_duplicates(subset="StudentID").set_index("StudentID")
df2 = df2.drop_duplicates(subset="StudentID").set_index("StudentID")

# ------------------ ROW CHANGES ------------------
print("\n========== 4. ROW CHANGES ==========")

added_rows = df2[~df2.index.isin(df1.index)]
deleted_rows = df1[~df1.index.isin(df2.index)]

if not added_rows.empty:
    print("\n🆕 Rows Added:")
    print(added_rows)
else:
    print("\nNo rows added")

if not deleted_rows.empty:
    print("\n❌ Rows Deleted:")
    print(deleted_rows)
else:
    print("\nNo rows deleted")

# ------------------ ALIGN DATA ------------------
df1, df2 = df1.align(df2, join="outer")

# ------------------ CELL-LEVEL DIFFERENCES ------------------
print("\n========== 5. CELL-LEVEL CHANGES ==========")

changes = []

for col in df1.columns:
    if col in df2.columns:
        for idx in df1.index:

            val1 = df1.loc[idx, col] if idx in df1.index else None
            val2 = df2.loc[idx, col] if idx in df2.index else None

            # Handle series case (duplicate safety)
            if isinstance(val1, pd.Series):
                val1 = val1.iloc[0]
            if isinstance(val2, pd.Series):
                val2 = val2.iloc[0]

            # Skip if both NaN
            if pd.isna(val1) and pd.isna(val2):
                continue

            if val1 != val2:
                changes.append({
                    "StudentID": idx,
                    "Column": col,
                    "Old": val1,
                    "New": val2
                })

changes_df = pd.DataFrame(changes)

if not changes_df.empty:
    for _, row in changes_df.iterrows():
        print(f"StudentID {row['StudentID']} | {row['Column']} : {row['Old']} → {row['New']}")
else:
    print("No cell-level changes")

# ------------------ NULL CHANGES ------------------
print("\n========== 6. NULL / MISSING ==========")

null_changes = changes_df[
    changes_df["Old"].isna() | changes_df["New"].isna()
]

if not null_changes.empty:
    for _, row in null_changes.iterrows():
        print(f"StudentID {row['StudentID']} | {row['Column']} NULL change")
else:
    print("No NULL changes")

# ------------------ CONSISTENCY CHECK ------------------
print("\n========== 7. CONSISTENCY CHECK ==========")

if "Score" in df2.columns:
    invalid = df2[df2["Score"] > 100]
    if not invalid.empty:
        print("⚠️ Invalid Scores (>100):\n", invalid)
    else:
        print("All scores valid")

# ------------------ SEMANTIC CHANGE ------------------
print("\n========== 8. SEMANTIC CHANGE ==========")

if "Marks" in df1.columns and "Score" in df2.columns:
    print("Marks column replaced by Score column")

# ------------------ AGGREGATE CHANGE ------------------
print("\n========== 9. AGGREGATE CHANGE ==========")

old_mean = df1.select_dtypes(include=np.number).mean()
new_mean = df2.select_dtypes(include=np.number).mean()

print("\nOld Mean Values:\n", old_mean)
print("\nNew Mean Values:\n", new_mean)

# ------------------ SAVE REPORT ------------------
print("\n========== 10. FINAL REPORT ==========")

if not changes_df.empty:
    changes_df.to_excel("ultimate_diff_report.xlsx", index=False)
    print("Report saved as ultimate_diff_report.xlsx")
else:
    print("No differences to save")