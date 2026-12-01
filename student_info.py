# My First Python Project
# Student Information System

name = "Pavan Kumar"
qualification = "B.Tech - ECE"
skills = ["Python", "C", "SQL"]
interests = ["VLSI", "Embedded Systems", "Software Development"]

print("===== STUDENT PROFILE =====")
print("Name:", name)
print("Qualification:", qualification)

print("\nTechnical Skills:")
for skill in skills:
    print("-", skill)

print("\nCareer Interests:")
for interest in interests:
    print("-", interest)

print("\nThank you for viewing my profile!")
