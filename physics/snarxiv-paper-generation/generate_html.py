import itertools, shutil, subprocess, csv, json
from pathlib import Path
from time import perf_counter
from config import *
from adapters import summarise, RUN_FIELDS

COLLECTION_DIR = Path("papers")

output_name = "analyzing_an_instanton"
output_names = {
1: "analyzing_an_instanton_consistent",
2: "analyzing_an_instanton_parodic"
}
output_type = {
1: "consistent",
2: "parodic"
}

tokens = {}
with open("summary.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        identifier = f"{row['model']}_{row['effort']}_{row['run']}"
        tokens[ identifier ] = row["output_tokens"]

for model, effort, i in itertools.product(MODELS, EFFORTS, range(1, AGENTS + 1)):

    model_response_file = COLLECTION_DIR / f"{model}_{effort}_{output_names[i]}.txt"
    if not model_response_file.is_file():
        break
        
    with open(model_response_file) as f:
        model_response = f.read()

    print(f"""
    <dt>
        <a>{model} ({effort})</a>
        [<a href='abs2pdf/{model}_{effort}_{output_names[i]}.pdf' title='Download pdf'>pdf {output_type[i]}</a>]
    </dt>
    <dd>
        <div class='meta'>
            <details>
            <summary>{tokens[f'{model}_{effort}_{i}']} tokens. Click to show/hide final model text response summary.</summary>
            <pre><code>{model_response}</code></pre>
            </details>
        </div>
    </dd>""")



