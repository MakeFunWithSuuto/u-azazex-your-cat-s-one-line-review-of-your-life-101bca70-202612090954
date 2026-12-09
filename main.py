import os

LINE = "You quit a $92k job to \"work from home\" and I now get 17 hours a day on your keyboard. Finally, a career move I endorse. Five stars. The dog is the only typo."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE)
