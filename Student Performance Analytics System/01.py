import numpy as np
roll_numbers = np.arange(range(1, 601)).reshape(-1, 1)
marks=np.random.randint(0,101,size=(600,4))
bonus = np.array([2, 0, 1, 3])
new_marks=marks+bonus
roll_numbers = np.hstack((roll_numbers, bonus))
all_marks=np.random.randint(0,101,size=(100,4))
adding=np.concatenate((marks, new_marks),axis=0)

stac=np.hstack((adding(1,11)))
print(stac)
p=np.split(adding, 5)
print(p)
count=np.count_nonzero(adding[:,1:]>90)
print(count)
avg=np.mean(adding[:,1:], axis=0)
print(avg)
