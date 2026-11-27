#1
empty=[]
print(empty)
#2
marks=[1,2,3]*10
#3
print(len(marks))
#4
print(marks[0])
print(marks[-1])
#5
three= marks[0:3]
print(three)
reversed= marks[::-1]
print(reversed)
def match(list):
    count=0
    marks=[]
    for mark in list:
        text=str(mark)
    