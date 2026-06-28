import csv
import os
import time
from google import genai

"""
IGNORE EVERYTHING BELOW HERE
"""

def clearConsole():
    os.system("cls" if os.name == "nt" else "clear")


"""
IGNORE EVERYTHING ABOVE HERE
"""

### SETUP PROCESS

print("SETUP: STANDBY")

logsFile = ""
logs = []
apiKey = ""

client = genai.Client(api_key=apiKey)

if logsFile == "":
    logsFile = input("PATH of log file (copy file as path): ")
else:
    print("SETUP: PATH PRESENT")

if apiKey == "":
    apiKey = input("Google Gemini API key: ")
else:
    print("SETUP: API KEY PRESENT")
clearConsole()

### Prepare data to be analyzed

with open(logsFile, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        logs.append(row)

"""eventIDS = []
dateAndTime = []
source = []

for row in logs:
    eventIDS.append(row["Event ID"])
    dateAndTime.append(row["Date and Time"])
    source.append(row["Source"])
    """
cleanLogs = []

for row in logs:
    cleanLogs.append({
        "Date and Time": row["Date and Time"],
        "Event ID": int(row["Event ID"]),
        "Source": row["Source"],
    })

### analyze data


prompt = f"""
You are a cybersecurity analyst.

Determine if this log shows a brute-force attack.

Rules:
- 4625 = failed login
- 4624 = successful login

If you think that a bruteforce attack is taking place, explain the situation like this:

'Suspected brute force
Date and time: [insert date and time here]
Confidence: [insert percent that you are confident in this]
Reason: [Explain here why you think there is a brute force attack. Do not make it very long. A researcher has to be able to look at it and see why you believe there is a brute force quickly.]
'

If you do not think a bruteforce attack is taking place, say 'Clear'

Logs:
{cleanLogs}
"""
response = client.models.generate_content(
    model = "gemini-3.5-flash",
    contents = prompt
)

if response.text == "google.genai.errors.ServerError: 503 UNAVAILABLE.":
    print("Model is unavailable. Try again later.")
else:
    print(response.text)
