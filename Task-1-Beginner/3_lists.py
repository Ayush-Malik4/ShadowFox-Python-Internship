# Lists - Task 1

justice_league = ["Superman", "Batman", "Wonder Woman", "Flash", "Aquaman", "Green Lantern"]  
# the starting list from the task
print(f"Original list {justice_league}")
# Step 1: number of members
number_of_members = len(justice_league)
print(number_of_members,"Member in Justice league")
# Step 2: add Batgirl and Nightwing
justice_league.append("Batgirl")
justice_league.append("Nightwing")
print("Added New Members:",justice_league)
# Step 3: Wonder Woman to the front
justice_league.remove("Wonder Woman")
justice_league.insert(0, "Wonder Woman")
print("New Team Leader:",justice_league)
# Step 4: separate Aquaman and Flash
justice_league.remove("Superman")
justice_league.insert(3,"Superman")
print("separate Aquaman and Flash",justice_league)
# Step 5: replace with the new team
justice_league = ["Cyborg", "Shazam", "Hawkgirl", "Martian Manhunter", "Green Arrow"]
print("New Team:", justice_league)
# Prediction: Cyborg will be the new leader
# Step 6: sort alphabetically, then check the new leader
justice_league.sort()
print("Sorted list:", justice_league)
print("New leader:", justice_league[0])


