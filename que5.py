logs = ["INFO", "ERROR", "ERROR", "INFO", "ERROR", "ERROR", "ERROR"]

current_streak = 0
max_streak = 0
count=0
for i in logs:
    if i == "ERROR":
        count+=1
        current_streak += 1
        
        if current_streak > max_streak:
            max_streak = current_streak
    else:
        current_streak = 0   # reset when INFO comes

print("total errors:",count,"Longest Streak:", max_streak)