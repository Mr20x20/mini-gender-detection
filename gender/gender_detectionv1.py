import subprocess

# reading names from names.txt
with open("names.txt", "r", encoding="utf-8") as file:
    names = [line.strip() for line in file if line.strip()]

def detect_gender(name):
    first_name = name.split()[0] # only first name

    prompt = f'''
You are an expert in Persian and English names.
Given the first name: "{first_name}", is this person most likely male or female?

Answer only with one word: male or female.
'''
    result = subprocess.run(
        ["ollama", "run", "llama3.2:3b", prompt],
        capture_output=True,
        text=True
    )

    output = result.stdout.strip().lower()
    if "female" in output:
        return "female"
    elif "male" in output:
        return "male"
    else:
        return "unknown"

# show results in terminal
male = female = unknown = 0

print("\n📋 Starting gender detection...\n")

for name in names:
    print(f"🔍 {name} →", end=' ')
    gender = detect_gender(name)
    print(gender)
    
    if gender == "male":
        male += 1
    elif gender == "female":
        female += 1
    else:
        unknown += 1

total = len(names)

print("\n📊 Statistics:")
print(f"   Males:   {male}")
print(f"   Females: {female}")
print(f"   Unknown: {unknown}")
print(f"   Total:   {total}")
