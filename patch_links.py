import json
import os

files_to_patch = [
    {
        "file": "02_causal_graphs_d_separation.ipynb",
        "replacements": [
            (
                "In Notebook 03, we will finally unleashed an algorithm onto the Sachs dataset! We will run the **PC Algorithm**—the most famous constraint-based causal discovery method—to see if it can recover the Sachs ground truth from the raw data alone.",
                "In **Notebook 03**, we will explore **Correlation Flow in DAGs** to understand how causality leaves measurable footprints in our synthetic and biological data."
            )
        ]
    },
    {
        "file": "03_correlation_flow_in_dags.ipynb",
        "replacements": [
            (
                "In **Notebook 04**, we will depart from perfect mathematical DAGs and get back into the Sachs biology laboratory, explicitly destroying elements of the Ground Truth DAG using Targeted Chemical Interventions.",
                "In **Notebook 04**, we will finally unleash an algorithm onto the Sachs dataset! We will run the **PC Algorithm**—the most famous constraint-based causal discovery method—to see if it can recover the Sachs ground truth from the raw data alone."
            )
        ]
    },
    {
        "file": "04_pc_algorithm.ipynb",
        "replacements": [
            (
                "Observational data only gives us a CPDAG and is highly susceptible to unmeasured confounders. To discover the absolute ground truth, scientists don't just *observe*—they *intervene*. \n",
                ""
            ),
            (
                "In **Notebook 04**, we will crack open the rest of the dataset. We will leverage the **Interventional Data** (what happened when proteins were chemically stimulated or inhibited) to break the Markov Equivalence limitations and strictly force the arrows into their definitive causal directions!",
                "In **Notebook 05**, we will explore a completely different approach to causal discovery. Instead of making discrete true/false decisions with statistical tests, we will frame DAG learning as a continuous mathematical optimization problem using the **NOTEARS Algorithm**."
            )
        ]
    }
]

for item in files_to_patch:
    fname = item["file"]
    with open(fname, "r", encoding="utf-8") as f:
        nb = json.load(f)

    for cell in nb.get("cells", []):
        if cell["cell_type"] == "markdown":
            new_source = []
            for line in cell.get("source", []):
                new_line = line
                for old_val, new_val in item["replacements"]:
                    new_line = new_line.replace(old_val, new_val)
                new_source.append(new_line)
            cell["source"] = new_source

    with open(fname, "w", encoding="utf-8") as f:
        json.dump(nb, f, indent=1, ensure_ascii=False)
        f.write("\n")

print("Link patches applied.")

# Now for Notebook 05: appending the intervention paragraph
nb5_file = "05_notears_algorithm.ipynb"
with open(nb5_file, "r", encoding="utf-8") as f:
    nb5 = json.load(f)

# check if we already appended it
already_appended = False
for cell in nb5["cells"]:
    if cell["cell_type"] == "markdown":
        if any("In **Notebook 06**" in line for line in cell.get("source", [])):
            already_appended = True
            break

if not already_appended:
    new_cell = {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "### What Next?\n",
            "Observational data only gives us a CPDAG and is highly susceptible to unmeasured confounders. To discover the absolute ground truth, scientists don't just *observe*—they *intervene*.\n",
            "\n",
            "In **Notebook 06**, we will crack open the rest of the dataset. We will leverage the **Interventional Data** (what happened when proteins were chemically stimulated or inhibited) to break the Markov Equivalence limitations and strictly force the arrows into their definitive causal directions!"
        ]
    }
    nb5["cells"].append(new_cell)
    with open(nb5_file, "w", encoding="utf-8") as f:
        json.dump(nb5, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("Notebook 05 appended with Next Step.")
else:
    print("Notebook 05 already contains the Next Step cell.")
