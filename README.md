# UV Workspace Example

This workspace demonstrates uv's workspace feature with three packages:
- **lib1**: Shared library
- **module1**: Depends on lib1
- **module2**: Depends on lib1

## Setup

```bash
# Initialize the workspace
uv sync

# Run module1
uv run -m module1

# Run module2
uv run -m module2
```

## Structure

```
my-workspace/
├── pyproject.toml              # Root workspace config
├── lib1/
│   ├── pyproject.toml
│   └── src/lib1/__init__.py
├── module1/
│   ├── pyproject.toml
│   └── src/module1/__init__.py
└── module2/
    ├── pyproject.toml
    └── src/module2/__init__.py
```
