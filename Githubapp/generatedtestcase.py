import google.generativeai as genai
import subprocess
api_key = "AIzaSyB_xDIme8qlsmY9WWjMXzzGdvvkTxxXI_g"
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

diff = subprocess.check_output(["git", "diff", "HEAD~1", "HEAD"], text=True)

with open ("calculator.py","r") as f:
    code = f.read()

prompt = f"""
You are a python testing engineer.
Source code:
{code}
Recent Changes:
{diff}
Generate pytest test cases that specifically validate the differences.
Return ONLY the python code
"""

response = model.generate_content(prompt)

with open("test_generated.py","w") as f:
    f.write(response.text)