# #Given a dictionary of students and their marks in various subjects, calculate and print the average marks for each student.
# a = input("Who's grade would you like to check? (Alice/Bob/Charlie): ")
# students = {
#     'Alice': {'Math': 85, 'Science': 90, 'English': 78},
#     'Bob': {'Math': 75, 'Science': 80, 'English': 88},
#     'Charlie': {'Math': 95, 'Science': 85, 'English': 92}
# }
# if a in students:
#     average = sum(students[a].values()) / len(students[a])
# print(f"{a}'s average marks: {average}")

# #Given a list of words, create a dictionary to count the frequency of each word using a loop.
# words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']
# amountofwords = {  
#     a: words.count(a) for a in words
# }
# print(amountofwords)

# #Given a dictionary of students and a list of days they were present, find students who attended more than 3 days.
# attendance = {
#     'Amit': ['Mon', 'Tue', 'Wed', 'Thu'],
#     'Priya': ['Mon', 'Tue'],
#     'Ravi': ['Tue', 'Wed', 'Thu', 'Fri', 'Sat']
# }
# for a in attendance:
#     if len(attendance[a]) > 3:
#         print(f"{a} attended more than 3 days.")

# #Given a dictionary of subjects and marks scored by students, find the student with the highest marks in each subject.
# marks = {
#     'Math': {'Alice': 90, 'Bob': 80, 'Charlie': 95},
#     'Science': {'Alice': 88, 'Bob': 92, 'Charlie': 85},
#     'English': {'Alice': 78, 'Bob': 85, 'Charlie': 82}
# }

# for subject,score in marks.items():
#     highscore = max(score.values())
#     for student, mark in score.items():
#         if mark == highscore:
#             print(f"The highest score in {subject} is {student} with {mark} marks.")
    