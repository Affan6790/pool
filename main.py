print("=== Swimming Pool Entry Checker ====")
print("Answer 3 Questions and i will let you enter\n")

age=int(input("How old are you? "))
can_swim=input("Can you swim 25 meters? (yes / no): ").strip().lower()
adult_here=input("Is an adult with you? (yes / no): ").strip().lower()

print("")
print("=== Entery Decision ===")
print("-" * 32)

if age < 4:
    print("Age Group   : Toddler")
elif age < 12:
    print("Age Group   : Child")
elif age < 18:
    print("Age Group   : Teen")
else:
    print("Age Group   : Adult")




if can_swim=="yes" and adult_here=="yes":
    print("Deep Pool : Allowed - you can swim and an adult is woth you.")
if age < 12 or can_swim=="no":
    print("Shallow End: Stay in the shallow end today.")
if not(adult_here=="yes"):
    print("Reminder : No adult with you - tell the lifeguard.")

print()
print("Enjoy Yourself !")

