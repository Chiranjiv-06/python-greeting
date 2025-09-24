from datetime import datetime

def greet(name):
    if not name.strip():
        raise ValueError("Name cannot be empty")
    hour = datetime.now().hour
    time_of_day = "morning" if hour < 12 else "afternoon" if hour < 18 else "evening"
    return f"Good {time_of_day}, {name}!"

if __name__ == "__main__":
    try:
        print(greet("GitHub User"))
    except ValueError as e:
        print(e)