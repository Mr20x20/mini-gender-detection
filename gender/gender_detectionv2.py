import subprocess
import html

# reading names from names.txt
with open("names.txt", "r", encoding="utf-8") as file:
    names = [line.strip() for line in file if line.strip()]

def detect_gender(name):
    first_name = name.split()[0]  # only first name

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

# showing progress in terminal
results = []
print("📋 Starting gender detection...\n")

for name in names:
    print(f"🔍 Detecting gender for: {name} ...", end=' ')
    gender = detect_gender(name)
    print(f"→ {gender}")
    results.append({"name": name, "gender": gender})

# statistics
male_count = sum(1 for item in results if item['gender'] == 'male')
female_count = sum(1 for item in results if item['gender'] == 'female')
unknown_count = sum(1 for item in results if item['gender'] == 'unknown')
total_count = len(results)

# creating HTML 
html_output = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Gender Detection Result</title>
    <style>
        body { background-color: #121212; color: #fff; font-family: sans-serif; padding: 20px; }
        .male { color: #4fc3f7; }
        .female { color: #f48fb1; }
        .unknown { color: #bdbdbd; }
        .name-box { margin-bottom: 8px; font-size: 1.2em; }
        .stats { 
            margin-top: 30px;
            padding: 15px;
            background-color: #1e1e1e;
            border-radius: 5px;
            font-size: 1.1em;
        }
        .stats-title { font-weight: bold; margin-bottom: 10px; }
    </style>
</head>
<body>
<h2>🧠 Gender Detection Result</h2>
"""

for item in results:
    safe_name = html.escape(item['name'])
    gender = item['gender']
    html_output += f'<div class="name-box {gender}">{safe_name} → {gender.capitalize()}</div>\n'

# add statistics
html_output += f"""
<div class="stats">
    <div class="stats-title">📊 Statistics:</div>
    <div>Total Males: <span class="male">{male_count}</span></div>
    <div>Total Females: <span class="female">{female_count}</span></div>
    <div>Unknown: <span class="unknown">{unknown_count}</span></div>
    <div>Total People: {total_count}</div>
</div>
"""

html_output += "</body></html>"

# save HTML
with open("result3.html", "w", encoding="utf-8") as f:
    f.write(html_output)

print("\n✅ All done! Check the result in 'result3.html'")