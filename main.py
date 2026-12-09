import os

LINE = "You quit a $92k job to \"work from home\", so now I get six meals a day and a heated keyboard. Finally, a career move I endorse. Five stars. Do not get rehired."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
