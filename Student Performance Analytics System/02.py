import numpy as np

# Generate roll numbers and marks
roll_numbers = np.arange(1, 601).reshape(-1, 1)
marks = np.random.randint(0, 101, size=(600, 4))

# Add bonus marks
bonus = np.array([2, 0, 1, 3])
new_marks = marks + bonus

# Combine roll numbers and new marks
roll_numbers_with_marks = np.hstack((roll_numbers, new_marks))

# Add 100 more students' marks
new_marks_extra = np.random.randint(0, 101, size=(100, 4))
all_marks = np.concatenate((marks, new_marks_extra))

# Show first 10 students' marks
stac = all_marks[:10, :]
print(stac)

# Split all marks into 5 equal parts
p = np.array_split(all_marks, 5)
print(p)

# Count number of marks greater than 90 (excluding first column)
count = np.count_nonzero(all_marks > 90)
print(count)

# Average marks for each subject
avg = np.mean(all_marks, axis=0)
print(avg)
