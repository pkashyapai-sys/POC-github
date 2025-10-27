import json
from graphviz import Digraph

# Step 1: Load the lineage JSON file
lineage_json="/Users/pankaj/PycharmProjects/POC/Files/test/test.json"
with open(lineage_json, "r") as f:
    lineage = json.load(f)

# Step 2: Initialize a Graphviz Digraph
dot = Digraph("DataLineage", format="png")
dot.attr(rankdir="LR", size="8,5")

# Step 3: Add nodes for main components
cmd = lineage["metadata"]["cmd_script"]
proc = lineage["metadata"]["stored_procedure_name"]
output_file = lineage["metadata"]["output_file"]

dot.node(cmd, f"CMD Script:\n{cmd}", shape="folder", style="filled", color="lightblue")
dot.node(proc, f"Stored Procedure:\n{proc}", shape="box", style="filled", color="lightgoldenrod")
dot.node(output_file, f"Output File:\n{output_file}", shape="note", style="filled", color="lightgreen")

# Step 4: Add input (source) tables
for table in lineage["input_tables"]:
    dot.node(table, f"Table:\n{table}", shape="cylinder", style="filled", color="lightgray")
    dot.edge(proc, table, label="reads from", dir="back")

# Step 5: Add edges for flow
dot.edge(cmd, proc, label="executes")
dot.edge(proc, output_file, label="writes to")

# Step 6: Render the diagram
dot.render("lineage_flow", view=True)
print("✅ Lineage graph generated as filelevel_lineage.png")