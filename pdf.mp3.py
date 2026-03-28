from fpdf import FPDF

text_data = """Short Story: The Boy Who Never Gave Up

Rahul was a quiet boy. He was not very good at studies and often felt sad.

Every day, he thought of improving, but he was scared of failing again.

One day, his father told him,
"Success comes to those who keep trying."

Those words stayed in his mind.

The next day, Rahul started studying for one hour. It was hard, but he didn’t stop.

Slowly, he began to understand his lessons better.

Months later, Rahul passed his exams with good marks.

He smiled and said,
"I didn’t win in one day, but I didn’t quit any day."

Moral:
Never give up, even if progress is slow.
"""

text_data = text_data.replace("’", "'")
text_data = text_data.replace("“", '"')
text_data = text_data.replace("”", '"')

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)

pdf.multi_cell(0, 10, text_data)
pdf.output("story2.pdf")

print("PDF created successfully!")


from pypdf import PdfReader
from gtts import gTTS

reader = PdfReader("story2.pdf")

full_text = ""

for page in reader.pages:
    content = page.extract_text()
    if content:
        full_text += content

tts = gTTS(text=full_text, lang="en")
tts.save("story2_audio.mp3")

print("MP3 file created successfully!")