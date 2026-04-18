import json

file_path = "results/moons_b0_classical_C_sweep.jsonl"

rows = []
with open(file_path) as f:
    for line in f:
        row = json.loads(line)
        rows.append({
            "C Value": row["sweep_value"],
            "Accuracy": row["metrics"]["accuracy"],
            "Precision": row["metrics"]["precision"],
            "Recall": row["metrics"]["recall"],
            "F1": row["metrics"]["f1"],
            "Balanced Accuracy": row["metrics"]["balanced_accuracy"],
            "Fit Time (s)": row["timing"]["fit_time"],
        })

print("\\begin{table}[H]")
print("\\centering")
print("\\begin{tabular}{ccccccc}")
print("\\toprule")
print("C Value & Accuracy & Precision & Recall & F1 & Balanced Accuracy & Fit Time (s) \\\\")
print("\\midrule")

for r in rows:
    print(
        f'{r["C Value"]:.1f} & '
        f'{r["Accuracy"]:.3f} & '
        f'{r["Precision"]:.3f} & '
        f'{r["Recall"]:.3f} & '
        f'{r["F1"]:.3f} & '
        f'{r["Balanced Accuracy"]:.3f} & '
        f'{r["Fit Time (s)"]:.3f} \\\\'
    )

print("\\bottomrule")
print("\\end{tabular}")
print("\\caption{Classical SVM performance on the \\texttt{make\\_moons} dataset for different values of $C$.}")
print("\\label{tab:classical_moons_c_sweep}")
print("\\end{table}")