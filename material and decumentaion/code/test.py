from graphviz import Digraph

# Create a new directed graph for the use case diagram
use_case_diagram = Digraph(format="png")
use_case_diagram.attr(rankdir="LR", size="10")

# Define styles for actors and use cases
use_case_diagram.attr('node', shape='ellipse', style='filled', color='lightblue', fontname="Arial")
use_case_diagram.attr('edge', fontname="Arial")

# Define actors
use_case_diagram.node("Student", shape="stick", color="black", label="Student")
use_case_diagram.node("Teacher", shape="stick", color="black", label="Teacher")
use_case_diagram.node("Admin", shape="stick", color="black", label="Admin")

# Define use cases
use_cases = [
    ("UC1", "Register/Login"),
    ("UC2", "Personalized Learning Path"),
    ("UC3", "Take Adaptive Quiz"),
    ("UC4", "Track Progress"),
    ("UC5", "Upload Course Materials"),
    ("UC6", "Monitor Student Performance"),
    ("UC7", "Manage Platform Settings"),
    ("UC8", "View Analytics Dashboard"),
    ("UC9", "Messaging/Feedback"),
    ("UC10", "Adjust Course Difficulty"),
    ("UC11", "Generate Reports")
]

# Add use cases to the diagram
for uc_id, uc_label in use_cases:
    use_case_diagram.node(uc_id, uc_label)

# Connect actors to use cases
connections = [
    ("Student", "UC1"), ("Student", "UC2"), ("Student", "UC3"), ("Student", "UC4"), ("Student", "UC9"),
    ("Teacher", "UC1"), ("Teacher", "UC5"), ("Teacher", "UC6"), ("Teacher", "UC9"), ("Teacher", "UC10"), ("Teacher", "UC11"),
    ("Admin", "UC1"), ("Admin", "UC7"), ("Admin", "UC8")
]

# Add connections to the diagram
for actor, use_case in connections:
    use_case_diagram.edge(actor, use_case)

# Render the diagram and save it
file_path = "/mnt/data/Adaptive_Learning_UseCase_Diagram"
use_case_diagram.render(file_path, format="png", cleanup=True)

file_path + ".png"