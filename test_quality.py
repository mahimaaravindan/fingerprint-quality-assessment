<<<<<<< HEAD
import os
import pandas as pd

from quality.quality_gate import quality_gate


DATA_FOLDER = "data"

rows = []

for category in os.listdir(DATA_FOLDER):

    category_path = os.path.join(DATA_FOLDER, category)

    if not os.path.isdir(category_path):
        continue

    for filename in os.listdir(category_path):

        image_path = os.path.join(category_path, filename)

        result = quality_gate(image_path)

        rows.append({

            "Image": filename,

            "Category": category,

            "Score": result["composite_score"],

            "Passed": result["passed"],

            "Guidance": ", ".join(result["guidance"])

        })


df = pd.DataFrame(rows)

print(df)

os.makedirs("outputs", exist_ok=True)

df.to_csv(

    "outputs/results.csv",

    index=False

)

print()

=======
import os
import pandas as pd

from quality.quality_gate import quality_gate


DATA_FOLDER = "data"

rows = []

for category in os.listdir(DATA_FOLDER):

    category_path = os.path.join(DATA_FOLDER, category)

    if not os.path.isdir(category_path):
        continue

    for filename in os.listdir(category_path):

        image_path = os.path.join(category_path, filename)

        result = quality_gate(image_path)

        rows.append({

            "Image": filename,

            "Category": category,

            "Score": result["composite_score"],

            "Passed": result["passed"],

            "Guidance": ", ".join(result["guidance"])

        })


df = pd.DataFrame(rows)

print(df)

os.makedirs("outputs", exist_ok=True)

df.to_csv(

    "outputs/results.csv",

    index=False

)

print()

>>>>>>> e62b68a (Added fingerprint dataset)
print("Results saved to outputs/results.csv")