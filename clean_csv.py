"""briar-csv-cleaner-jolt utility for profile 0006."""
PROJECT = "briar-csv-cleaner-jolt"
PROFILE = "0006"

def run(value):
    return {"project": PROJECT, "profile": PROFILE, "value": value}

if __name__ == "__main__":
    print(run("ready"))
