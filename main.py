import os

LINE = "You quit your $92k job to \"find yourself.\" I found you first: warm, horizontal, two metres from the treat drawer. Five stars. Please never find anything else."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
