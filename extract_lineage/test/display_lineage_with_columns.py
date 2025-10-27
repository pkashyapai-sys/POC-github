import json
from graphviz import Digraph

# read json
#lineage_json="/Users/pankaj/PycharmProjects/POC/Files/test/complete_test.json"
lineage_json="/Users/pankaj/PycharmProjects/POC/Files/test/complete_test.json"
with open(lineage_json, "r") as f:
    lineage = json.load(f)

dot = Digraph("ColumnLevelLineage", format="png")
dot.attr(rankdir="LR", size="10,6")

##dot = Digraph("ColumnLevelLineage", format="jpeg")
#dot.attr(rankdir="LR", size="10,8")

# Main entities
cmd = lineage["metadata"]["cmd_script"]
proc = lineage["metadata"]["stored_procedure_name"]
output_file = lineage["metadata"]["output_file"]

# Add main nodes
dot.node(cmd, f"CMD Script\n({cmd})", shape="folder", style="filled", color="lightblue")
dot.node(proc, f"Stored Procedure\n({proc})", shape="box", style="filled", color="lightgoldenrod")
dot.node(output_file, f"Output File\n({output_file})", shape="note", style="filled", color="lightgreen")

# Input tables
for table in lineage["input_tables"]:
    dot.node(table, f"Table\n({table})", shape="cylinder", style="filled", color="lightgray")
    dot.edge(proc, table, label="reads from", dir="back")

# Process flow edges
dot.edge(cmd, proc, label="executes")
dot.edge(proc, output_file, label="writes to")

# Column-level lineage (optional)
if "column_lineage" in lineage:
    for mapping in lineage["column_lineage"]:
        src = f"{mapping['source_table']}.{mapping['source_column']}"
        tgt = f"{mapping['target_file']}.{mapping['target_column']}"
        dot.node(src, src, shape="ellipse", style="filled", color="white")
        dot.node(tgt, tgt, shape="ellipse", style="filled", color="white")
        dot.edge(src, tgt, label="maps to", color="gray")

# Render the graph
dot.render("column_level_lineage", view=True)
print(" complete lineage generated column_level_lineage.png")