import time

# TODO обратный таймер

seconds = 0
minutes = 30
hours = 1

while hours > 0 or minutes > 0 or seconds > 0:
    print(f"{hours:02}:{minutes:02}:{seconds:02}", end="\r")
    time.sleep(1)  # Ждем 1 секунду

    if seconds == 0:
        if minutes == 0:
            if hours == 0:
                break
            hours -= 1
            minutes = 59
        else:
            minutes -= 1
        seconds = 59
    else:
        seconds -= 1

print("\nВремя вышло!")
