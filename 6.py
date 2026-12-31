#array
subject = [56, 75, 98, 88, 66]
subject[4] = 54

avg = sum(subject) / len(subject)
print(avg)
print(max(subject))
print(min(subject))

detail = ['Dhanshri ', True, 67, 990.25]
print(detail[:2])
print(detail[1:])

#append
print("before adding new no", subject)
subject.append(0)
print("after adding new no", subject)

#insert
subject.insert(100, 3)
subject.insert(3, 100)

#extend
print("before extend new part", subject)
subject.extend([75, 98, 88])
print("after extend new part", subject)

#traversal
print(subject[0])
print(subject[1])
print(subject[2])