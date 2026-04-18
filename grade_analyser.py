scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]
average = sum(scores) / len(scores)

#lists for passing and failing grades
passing_list = list(s for s in scores if s > 60)
failing_list = list(s for s in scores if s < 60)

percent_pass = len(passing_list) / len(scores) * 100
percent_fail = len(failing_list) / len(scores) * 100
print("=== Grade Analyser ===")


# organize scores
print(f"Total scores: {len(scores)}")
print(f"Average score: {average:.1f}")
print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
print(f"Passing: {len(passing_list)} ({percent_pass}%)")
print(f"Failing: {len(failing_list)} ({percent_fail}%)")
print("\nGrade distribution")

# categorize scores
counts = {"A" : 0, "B" : 0, "C" : 0, "D" : 0, "F" : 0}

# s represents individual scores in the scores list
# (grade,count) represents (key,value e.g. "A" : 0,) in counts.items() dictionary
for s in scores:
     if s >= 90: counts["A"] += 1
     elif s >= 80: counts["B"] += 1
     elif s >= 70: counts["C"] += 1
     elif s >= 60: counts["D"] += 1
     else: counts["F"] += 1
for grade, count in counts.items():
    print(f"{grade}: {count} students")

# add new scores

print("\n---Add more scores---")

while True:
    entry = input("Enter new score, or type 'done' to exit:  ")
    if entry.lower() == 'done':
        break
    try:
        score = int(entry)
        scores.append(score)
        new_average = sum(scores) / len(scores)
        print(f"\nAverage score: {new_average:.1f}")
    
    except ValueError:
        print("Please enter a valid number")      
        
          
# used Google AI to answer all of my questions 


