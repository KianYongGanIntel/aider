import sys
from aider.repomap import RepoMap

class DummyIO:
    def tool_output(self, msg): print(msg)
    def tool_warning(self, msg): print("WARNING:", msg)
    def tool_error(self, msg): print("ERROR:", msg)
    def read_text(self, fname):
        try:
            with open(fname, "r", encoding="utf-8") as f:
                return f.read()
        except Exception:
            return ""

# Dummy model for token counting
class DummyModel:
    def token_count(self, text):
        # Simple token count: number of words
        return len(text.split())

# List the files or directories you want to analyze
import glob

# List the files or directories you want to analyze
chat_files = ["aider/main.py"]
# Include all Python files in the aider directory
other_files = glob.glob("aider/*.py")

# Create the RepoMap instance
rm = RepoMap(root=".", io=DummyIO(), main_model=DummyModel())

# Call the method and print the result
result = rm.get_ranked_tags_map(chat_files, other_files)
print(result)
rm.export_graph_png(chat_files, other_files, output_path="ky-repomap_graph.png")
print("Graph exported to ky-repomap_graph.png")