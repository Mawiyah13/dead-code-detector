import argparse
import os
import sys

from analyzer.file_scanner import get_python_files
from analyzer.function_scanner import analyze_file


def run_detector(project_path):
    """
    Core logic for dead code detection.
    This function is reusable by both CLI and Flask.
    """
    all_defined = set()
    all_called = set()

    python_files = get_python_files(project_path)

    for file in python_files:
        defined, called = analyze_file(file)
        all_defined |= defined
        all_called |= called

    dead_functions = sorted(all_defined - all_called)

    return {
        "project_path": project_path,
        "dead_functions": dead_functions,
        "count": len(dead_functions)
    }


def main():
    parser = argparse.ArgumentParser(
        description="Dead Code & Unused API Detector"
    )

    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to the Python project to scan (default: current directory)"
    )

    args = parser.parse_args()
    project_path = args.path

    if not os.path.exists(project_path):
        print("❌ Error: Provided path does not exist.")
        sys.exit(1)

    result = run_detector(project_path)

    print("\n📄 DEAD CODE REPORT")
    print(f"📂 Scanned Path: {project_path}\n")

    if result["dead_functions"]:
        print("❌ Dead Functions:")
        for func in result["dead_functions"]:
            print("-", func)

        sys.exit(1)   
    else:
        print("✅ No dead functions found.")
        sys.exit(0)  


if __name__ == "__main__":
    main()
