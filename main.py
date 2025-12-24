import argparse
import os

from analyzer.file_scanner import get_python_files
from analyzer.function_scanner import analyze_file


def run_detector(project_path):
    all_defined = set()
    all_called = set()

    python_files = get_python_files(project_path)

    for file in python_files:
        defined, called = analyze_file(file)
        all_defined |= defined
        all_called |= called

    dead_functions = all_defined - all_called

    print("\n📄 DEAD CODE REPORT\n")

    if dead_functions:
        print("❌ Dead Functions:")
        for func in dead_functions:
            print("-", func)
    else:
        print("✅ No dead functions found.")


def main():
    parser = argparse.ArgumentParser(
        description="Dead Code & Unused API Detector"
    )

    parser.add_argument(
        "path",
        help="Path to the Python project to scan"
    )

    args = parser.parse_args()
    project_path = args.path

    if not os.path.exists(project_path):
        print("❌ Error: Provided path does not exist.")
        return

    run_detector(project_path)


if __name__ == "__main__":
    main()
