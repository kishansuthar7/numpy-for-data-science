# Tests

Run the learning-script smoke tests from the repository root:

```powershell
.\.venv\Scripts\python.exe -m pytest
```

`test_learning_scripts.py` executes the main demonstration and each of the
five exercises in a separate Python process. It checks successful termination
and selected output values. These are smoke tests for the learning scripts;
when reusable functions are introduced under `src/`, add focused unit tests
for normal cases, invalid inputs, and edge cases.
