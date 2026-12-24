# Extra session 2 · Debug input from a file

## Before class

Complete [Debug Python in VS Code](../extra_vscode_debugger/1_student_lesson.md). Open [`2_debug_input.py`](2_debug_input.py), [`input.txt`](input.txt), and [`expected_output.txt`](expected_output.txt). The input file lists the values. The expected output file records the exact result to check.

| Term | Meaning |
|---|---|
| **Path** | The location of a file. |
| **Working folder** | The folder used to find a relative path such as `input.txt`. |
| **Parse** | Turn text into values the program can use. Here, turn each line into an integer. |

## Read the input and expected output

The input file has one integer per line. Blank lines are skipped. The supplied file contains `4`, `10`, and `13` on three lines. The script passes these integers and the fixed limit `10` to `first_over`.

Return the first number in file order that is strictly above the limit. A number equal to the limit does not qualify. Return `None` (no value found) if no number qualifies. The script prints that result, so the expected first output is `13`. Use `expected_output.txt` to compare by eye.

## Run the same input twice

In a terminal, start from the ClassKicki root. Give the script the path to this session's input file.

Windows PowerShell

```powershell
py exams/extra_file_input_debugging/2_debug_input.py exams/extra_file_input_debugging/input.txt
```

macOS Terminal

```bash
python3 exams/extra_file_input_debugging/2_debug_input.py exams/extra_file_input_debugging/input.txt
```

On Windows, use `python` if your Python installation does not provide `py`. Match the output in the terminal against `expected_output.txt`. The original program intentionally prints 10, so the first run is a mismatch.

The script uses its own folder's `input.txt` by default. A file path you pass explicitly is resolved from the current working folder.

## Debug this file in VS Code

Open the ClassKicki **root folder** in VS Code. Use **Run → Open Configurations** to open `.vscode/launch.json`. You can add this entry to an existing `configurations` list. If you are making the file from scratch, use this complete example. The same configuration works on Windows and macOS.

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug input file",
      "type": "debugpy",
      "request": "launch",
      "program": "${workspaceFolder}/exams/extra_file_input_debugging/2_debug_input.py",
      "args": ["${workspaceFolder}/exams/extra_file_input_debugging/input.txt"],
      "console": "integratedTerminal"
    }
  ]
}
```

In the settings above, `${workspaceFolder}` means the folder open in VS Code. `program` is the Python file to run. `args` passes the input file path to that program.

1. Set a breakpoint on the line that starts with `lines =` in `2_debug_input.py`. Select **Debug input file** in **Run and Debug**, then press **F5**.
2. Inspect `args.input_file` (the input path). Step Over once to see `lines` become `["4", "10", "13"]`. Step Over again to see `values` become `[4, 10, 13]`.
3. Set a second breakpoint on the comparison in `first_over`. Continue until the input equals the limit and compare the condition with the exercise's wording.
4. After fixing the comparison, rerun the supplied file. For each extra case, put those numbers in `input.txt`, one per line. Save and rerun. Restore the supplied values when finished.

| Extra input on separate lines | Expected output |
|---|---:|
| `4`, `9`, `14` | `14` |
| `4`, `10` | `None` |
| Empty file | `None` |

**Quick Check.** If you get `FileNotFoundError`, which path should you inspect first? If the parsed values are correct, where should you place your next breakpoint?

## Reuse this process

Keep a small input and its expected output together. Verify the path, parsed values, and return value in that order. At the end, rerun the original case and the other examples for the question.

[VS Code Python launch settings](https://code.visualstudio.com/docs/python/debugging#set-configuration-options)
