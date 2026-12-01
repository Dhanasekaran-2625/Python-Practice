
marks = [100, 50, 60, 70, 90]
print("all marks:", marks)

marks.append(66)
print("all marks:", marks)

marks.insert(1, 88)
print("all marks:", marks)

marks.remove(100)
print("all marks:", marks)

maximum_mark = max(marks)
print("maximum mark:", maximum_mark)

mininum_mark = min(marks)
print("minimum mark:", mininum_mark)

total_mark = sum(marks)
print("total mark:", total_mark)

average_mark = total_mark / len(marks)
print("average mark:", average_mark)

marks.sort()
print("marks in ascending:", marks)

count = 0
for mark in marks:
    if mark> 75:
        count = count + 1
print("students above:", count)

count = 0

for mark in marks:
    if mark>= 50:
        count = count + 1
print("greater than or equal to:", count)

