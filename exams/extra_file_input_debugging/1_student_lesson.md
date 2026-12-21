# Extra session 2 · Debug input from a file

## Before class

Complete [Debug Python in VS Code](../extra_vscode_debugger/1_student_lesson.md). Open [`2_debug_input.py`](2_debug_input.py), [`input.txt`](input.txt), and [`expected_output.txt`](expected_output.txt). The input file lists the values. The expected output file records the exact result to check.

| Term | Meaning |
|---|---|
| **Path** | The location of a file. |
| **Working folder** | The folder used to find a relative path such as `input.txt`. |
| **Parse** | Turn text into values the program can use. Here, turn each line into an integer. |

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

1. Set a breakpoint just before `read_text` in `2_debug_input.py`. Select **Debug input file** in **Run and Debug**, then press **F5**.
2. Inspect `args.input_file`. Step over the next two lines. Compare the raw `lines` with the integer list `values`.
3. Set a second breakpoint on the comparison in `first_over`. Continue until the input equals the limit and compare the condition with the exercise's wording.
4. After fixing the comparison, rerun the same file. Then try a file with no qualifying value.

| Extra input on separate lines | Expected output |
|---|---:|
| `4`, `9`, `14` | `14` |
| `4`, `10` | `None` |
| Empty file | `None` |

**Quick Check.** If you get `FileNotFoundError`, which path should you inspect first? If the parsed values are correct, where should you place your next breakpoint?

## Reuse this process

Keep a small input and its expected output together. Verify the path, parsed values, and return value in that order. At the end, rerun the original case and the other examples for the question.

[VS Code Python launch settings](https://code.visualstudio.com/docs/python/debugging#set-configuration-options)
