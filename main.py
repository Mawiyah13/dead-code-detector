from analyzer.file_scanner import get_python_files
from analyzer.function_scanner import analyze_file

project_path = "./sample_project"

all_defined = set()
all_called = set()

for file in get_python_files(project_path):
    defined, called = analyze_file(file)
    all_defined |= defined
    all_called |= called

dead_functions = all_defined - all_called

print("Dead Functions:")
for func in dead_functions:
    print("-", func)
