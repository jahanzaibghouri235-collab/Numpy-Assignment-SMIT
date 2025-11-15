import numpy as np

# Task 1
temps = np.array([
    [30, 32, 31, 29, 28, 27, 26],  # City A
    [22, 21, 23, 24, 25, 26, 24],  # City B
    [15, 17, 16, 18, 19, 20, 21]   # City C
])

# 1. max temp in City A
max_cityA = temps[0].max()
print("Max temp in City A:", max_cityA)

# 2. Day with highest temp overall
day_highest = np.argmax(temps.max(axis=0)) + 1
print("Day with highest temperature:", day_highest)

# 3. which city is generally warmer
avgA = temps[0].mean()
avgB = temps[1].mean()
if avgA > avgB:
    print("City A is generally warmer")
else:
    print("City B is generally warmer")


# Task 2
Student_data = {
    "st-1":{"Maths":85,"Urdu":70,"Sindhi":40,"Chemistry":90,"Physics":60},
    "st-2":{"Maths":70,"Urdu":75,"Sindhi":40,"Chemistry":90,"Physics":60},
    "st-3":{"Maths":80,"Urdu":70,"Sindhi":95,"Chemistry":90,"Physics":60},
    "st-4":{"Maths":80,"Urdu":70,"Sindhi":50,"Chemistry":85,"Physics":60},
    "st-5":{"Maths":80,"Urdu":75,"Sindhi":40,"Chemistry":90,"Physics":60}
}

# 1. Max and Min marks in every subject
subjects = list(Student_data["st-1"].keys())
for sub in subjects:
    marks = {st: Student_data[st][sub] for st in Student_data}
    max_st = max(marks, key=marks.get)
    min_st = min(marks, key=marks.get)
    print(sub, "- Max:", marks[max_st], "by", max_st, "| Min:", marks[min_st], "by", min_st)

# 2. Max and Min marks of every student
for st, subs in Student_data.items():
    max_sub = max(subs, key=subs.get)
    min_sub = min(subs, key=subs.get)
    print(st, "- Max:", max_sub, subs[max_sub], "| Min:", min_sub, subs[min_sub])

# 3. Rank students on total marks
totals = {}
for st, subs in Student_data.items():
    totals[st] = sum(subs.values())

ranked = sorted(totals.items(), key=lambda x: x[1], reverse=True)
print("\nRanking of students (high to low):")
for i, (st, total) in enumerate(ranked, start=1):
    print(f"{i}. {st} - {total}")
