import pandas as pd

n = int(input())

names = []
marks = []
attendance = []

for i in range(n):
    name, m, a = input().split()

    names.append(name)
    marks.append(int(m))
    attendance.append(int(a))

df = pd.DataFrame({
    "Name": names,
    "Marks": marks,
    "Attendance": attendance
})

result = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

result = result.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

if result.empty:
    print("No Eligible Students")
else:
    print(result.to_string(index=False))

print("Total Eligible Students:", len(result))
