def check_attendance():
    held = int(input("Enter total classes held: "))
    attended = int(input("Enter classes attended: "))
    
    current_pct = (attended / held) * 100
    print(f"\nCurrent Attendance: {current_pct:.2f}%")
    
    if current_pct >= 75:
        bunkable = int((attended - 0.75 * held) / 0.75)
        print(f"Status: Safe! You can miss {bunkable} more class(es).")
    else:
        needed = int((0.75 * held - attended) / 0.25) + 1
        print(f"Status: Shortage! You must attend the next {needed} class(es).")

def calculate_sgpa():
    grade_points = {'S': 10, 'A': 9, 'B': 8, 'C': 7, 'D': 6, 'E': 5, 'F': 0}
    num_subjects = int(input("\nHow many subjects? "))
    
    total_credits = 0
    earned_points = 0
    
    for i in range(num_subjects):
        credits = float(input(f"Subject {i+1} credits (e.g., 4 or 5): "))
        grade = input(f"Subject {i+1} expected grade (S/A/B/C/D/E/F): ").upper()
        
        if grade in grade_points:
            total_credits += credits
            earned_points += credits * grade_points[grade]
            
    sgpa = earned_points / total_credits if total_credits > 0 else 0
    print(f"\nEstimated SGPA: {sgpa:.2f}")

# Main Menu
while True:
    print("\n--- PESU Sem 1 Helper ---")
    print("1. Check Attendance")
    print("2. Calculate SGPA")
    print("3. Exit")
    
    choice = input("Choose an option (1/2/3): ")
    if choice == '1':
        check_attendance()
    elif choice == '2':
        calculate_sgpa()
    elif choice == '3':
        break
    else:
        print("Invalid choice. Try again.")
