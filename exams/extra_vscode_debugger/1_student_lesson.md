# Extra session 1 · Debug Python in VS Code

## Before class

Allow 10 minutes. Open the ClassKicki folder in VS Code and install Microsoft's **Python** and **Python Debugger** extensions.

| Term | Meaning |
|---|---|
| **Interpreter** | The Python installation that runs your program. |
| **Breakpoint** | A line where the debugger pauses before running the line. |
| **Step Over** | Run the highlighted line and pause on the next line. |
| **Continue** | Run until the next breakpoint or the end of the program. |

## Start on Windows or macOS

| Action | Windows | macOS |
|---|---|---|
| Open the Command Palette | Ctrl+Shift+P | Cmd+Shift+P |
| Open Run and Debug | Ctrl+Shift+D | Cmd+Shift+D |
| Start or continue debugging | F5 | F5 or Fn+F5 |
| Step over one line | F10 | F10 or Fn+F10 |

In the Command Palette, run **Python: Select Interpreter**. Choose the same Python you use in the terminal. If a function key controls the computer, use the corresponding **Run** menu item or the debugger toolbar.

Open [`2_debug_example.py`](2_debug_example.py). Click the margin beside `if value >= limit:` to set a red breakpoint. Press **F5**, select **Python Debugger** if asked, and choose **Python File**. You can also use **Run → Start Debugging**.

## Follow one failed case

The program should count values strictly above 10 in `[8, 10, 12, 15]`. Its first run prints 3. The expected output is 2.

1. Look at **Variables** when the program pauses. Note the current `value`, `limit`, and `count`.
2. Choose **Continue** until `value` becomes 10. Predict what should happen before you choose **Step Over**.
3. Change the comparison after you can explain the mismatch. Run the original input again.
4. Check a list where every value equals the limit and one where every value is above it.

**Quick Check.** Which value reveals the mistake? What should the count be for `[10, 10]`?

```text
Input:
Expected:
Actual:
First line where a value differs:
```

## Use it in other lessons

Pick one failing case from the checker. Set a breakpoint in your own function. Inspect the first value that differs from your prediction. Rerun that case after a change, then run the whole question.

[Python debugging in VS Code](https://code.visualstudio.com/docs/python/debugging) · [VS Code debugger controls](https://code.visualstudio.com/docs/debugtest/debugging)
