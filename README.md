# firsttest

A small Python example that prints `Hello, World!`.

## Requirements

- Python 3

## Run the application

From the project root:

```powershell
python .\src\main.py
```

Output:

```text
Hello, World!
Hello, World3!
```

## Run the tests

```powershell
python -m unittest discover -s test -p "test_*.py"
```

The tests verify the printed output and that `main()` returns `None`.
