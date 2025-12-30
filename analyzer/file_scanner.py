import os
IGNORE_DIRS = {
    "venv",
    ".git",
    "__pycache__",
    "site-packages",
    "node_modules",
    "dist",
    "build",
    ".eggs",
    ".mypy_cache",
    ".pytest_cache",
    "coverage",
    "analyzer"   
}
IGNORE_PATTERNS = (
    ".",        
    "cache",    
    "env"       
)
IGNORE_FILES = {
    "__init__.py",
    "app.py"    
}
def should_ignore(dir_name: str) -> bool:
    
    name = dir_name.lower()

    if dir_name in IGNORE_DIRS:
        return True

    for pattern in IGNORE_PATTERNS:
        if pattern in name:
            return True

    return False


def get_python_files(path: str):
    
    py_files = []

    for root, dirs, files in os.walk(path):
        # Prevent walking into ignored directories
        dirs[:] = [d for d in dirs if not should_ignore(d)]

        for file in files:
            if file.endswith(".py") and file not in IGNORE_FILES:
                py_files.append(os.path.join(root, file))

    return py_files
