# Age Group Categorization
#  Classify a person's age group: Child(<13),Teenager(13-19),Adult(20-59),Senior(60+)
age = int(input("Provide me age of the person: "))

# if age < 13:
#     print("Child")
# elif (age >= 13 and age <= 19):
#     print("Teenager")
# elif (age >=20 and age <=59):
#     print("Adult")
# elif (age >=60):
#     print("Senior")


# more simpler way
# if age < 13:
#     print("Child")
# elif 13 <= age <=19:
#     print("Teenager")
# elif 20 <= age <=59:
#     print("Adult")
# elif age >=60:
#     print("Senior")


if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior")