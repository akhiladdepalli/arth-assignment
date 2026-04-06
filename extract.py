import sys
import subprocess

try:
    import pypdf
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pypdf"])
    import pypdf

reader = pypdf.PdfReader('ai_ticket_sys_question.pdf')
text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

with open('question.txt', 'w', encoding='utf-8') as f:
    f.write(text)
print("Done")
