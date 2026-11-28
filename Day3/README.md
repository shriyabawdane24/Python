# Day 3 - Loops and Functions

This practice demonstrates repeating tasks with loops, organizing reusable code with functions, and checking Windows service status.

## What I Practiced

### Loops

`loop.py` demonstrates iterating through numbers using `for` loops and the `range()` function. It also covers starting values, ending values, positive and negative step values, and pauses between iterations.

The file also uses a `while` loop to repeat code based on a condition and includes a basic website-monitoring example that checks status continuously.

### Functions

`function.py` demonstrates creating and calling functions. It covers functions without parameters, parameterized functions, calculations inside functions, and returning a result using `return`.

### Service Status Task

`task.py` demonstrates checking the status of a Windows service. It uses a function to accept a service name, runs the Windows `sc` command to retrieve the status, and prints the result.

## Run the examples

From the repository root:

```powershell
python Day3\loop.py
python Day3\function.py
python Day3\task.py
```

## Notes

- `loop.py` includes an infinite `while True` monitoring loop. Stop it with `Ctrl+C`.
- `task.py` queries the Windows `BITS` service and is intended to run on Windows.
