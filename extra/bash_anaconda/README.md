# Bash and Anaconda

**Start with one question.** When you press Run in VS Code, which Python runs your file?

**Before class.** Open your usual ClassKicki folder. Keep your current venv.
Have [`where_python.py`](where_python.py) ready. Check bCourses for installation instructions first.
If your course requires Windows tools, follow that route instead of installing a second copy in WSL.

**Choose your route.** Start with Steps 1–4. If Conda works, go straight to Step 7.
Otherwise, follow Step 5 for your system, then Step 6.
Finish Steps 8–9 to compare both interpreters and return to your original setup.

## 1. What do we already use?

| Tool | Job | What to look for |
|---|---|---|
| Windows Subsystem for Linux (WSL) | Runs a Linux environment on Windows. | Ubuntu in Windows Terminal |
| Terminal | A window for typing commands. | The terminal panel in VS Code |
| Bash | A shell (a program that reads and runs commands). | It understands `pwd`, `ls` and `cd`. |
| Python | An interpreter (a program that runs Python code). | Its path tells you which copy runs. |
| venv | Creates an isolated environment using an existing Python installation. | A project folder such as `.venv` |
| Conda | Manages environments, Python versions and packages (installed libraries). | An environment name such as `ds200` |
| Anaconda Distribution | Includes Python, Conda and many data science libraries. | The initial environment is called **base**. |
| VS Code | Edits files and starts programs using a selected interpreter. | Python: Select Interpreter |

**Keep both environments.** Use the existing venv for previous work. Use a separate Conda environment for school practice.
Switch between them in separate terminals. They can read the same Python file.

## 2. Check the current terminal

On Windows, open **Ubuntu** from Start. In VS Code, check the lower-left corner for **WSL: Ubuntu**.
On a Mac, open **Terminal**. A Mac often uses zsh (another shell).

If you see `>>>`, type `exit()` first. If you see `PS C:`, open Ubuntu before continuing.

```bash
pwd
ls -a
uname -s
uname -m
ps -p $$ -o comm=
printf 'venv=%s\nconda=%s\n' "$VIRTUAL_ENV" "$CONDA_PREFIX"
command -v python3
command -v conda
```

| Result | Meaning | Next step |
|---|---|---|
| Linux and bash | You are using Bash on Linux. | In WSL, use the Linux installer. |
| Darwin and zsh | You are using zsh on macOS. | Keep zsh for setup. You can practise Bash separately. |
| A path after venv= | Your virtual environment is active. | Record its path before switching. |
| A path after conda= | A Conda environment is active. | Check its location in Step 4. |
| No result for conda | This shell cannot find Conda. | Check existing installations before downloading. |

The prompt alone is not conclusive. Two shells can look identical.

**Quick Check.** Does seeing `(base)` prove that you are using Bash?

```text
My prediction:

What I observed:

```

## 3. Practise Bash with the existing venv

Open the ClassKicki folder in your usual VS Code window. Start a terminal there.
If the shell is zsh, enter `bash` for the folder exercise. Enter `exit` before activating the venv.

```bash
pwd
ls
cd exams/e2
ls
cd ../..
pwd
```

The two paths should match. If the folder is missing, use **File → Open Folder** to open ClassKicki.

If your venv is already active, skip the activation line.
Replace `.venv` with the environment folder you actually use, such as `venv`.
If it lives elsewhere, use the absolute path from Step 2.
If Conda is active, run `conda deactivate` until the Conda path is empty.
If you have no existing venv, skip activation and record your current Python path.
Use `python3` if your system does not have a `python` command.

```bash
source .venv/bin/activate
python -c "import sys; print(sys.executable)"
python -m pip --version
```

Write down both paths. The Python path should end in the environment's `bin/python`.
If activation fails, stop and locate the existing folder. Do not recreate it over your work.

**Try it.** Create a separate folder at home called `ds200-check`. Keep it outside ClassKicki.

```bash
mkdir -p "$HOME/ds200-check"
cd "$HOME/ds200-check"
code .
```

If `code` is unavailable, use **File → Open Folder** instead.
In WSL, use the VS Code **WSL** extension and **WSL: Reopen Folder in WSL**.

Copy `where_python.py` into the `ds200-check` folder. Keep the original file unchanged.
If you do not have the file, create it with this code and save it.

```python
import sys

print("Python:", sys.executable)
print("Version:", sys.version.split()[0])
print("Environment:", sys.prefix)
```

Run this in the original terminal with the venv active.

```bash
python where_python.py
```

Record the result. Leave this terminal open for comparison.

## 4. Check before installing

Open a **fresh Ubuntu or Mac terminal** outside VS Code. This avoids automatic venv activation.
Repeat Step 2. If a venv is active, run `deactivate` first.

```bash
command -v conda
ls -d "$HOME/anaconda3" "$HOME/miniconda3" /opt/anaconda3 2>/dev/null
```

- If Conda is available, run the checks below and skip installation.
- If a folder appears without a command, use Step 6 with that folder.
- If neither appears, check whether you installed to a custom path. Then use Step 5.
- If you find Miniconda, you already have Conda. Confirm whether school requires the full distribution.

```bash
conda --version
conda info --base
conda env list
```

The star marks the active environment. A WSL installation should use a Linux path.
A Windows installation on the C drive is separate. Avoid mixing Windows Python with Linux libraries.

## 5. Install Anaconda Distribution once

Use **one** route. If bCourses specifies a version, use its matching installer and checksum.
The examples below use Anaconda Distribution **2026.07-1** from the official archive.
The Linux download is about 1 GB. Allow several additional GB for installation and environments.

### Windows with WSL · Ubuntu

Run these commands in Ubuntu. Check the machine type and free space in your home folder.

```bash
uname -m
df -h "$HOME"
command -v curl
```

If curl is missing on Ubuntu, run `sudo apt update` and then `sudo apt install curl`.
Do not run the Anaconda installer with sudo.

For **x86_64**, copy this block. If neither architecture matches, stop and check the course guide. For **aarch64**, use the alternative below instead.

```bash
mkdir -p "$HOME/ds200-check"
cd "$HOME/ds200-check"
file=Anaconda3-2026.07-1-Linux-x86_64.sh
curl -fL "https://repo.anaconda.com/archive/$file" -o "$file"
sha256sum "$file"
```

Expected SHA-256 (a fingerprint of the downloaded file) for x86_64:

`9f49042048e9a8220c1cddf9192054290724052d3b2a86f938f9f5edd911db8f`

**Alternative · Linux aarch64 only**

```bash
mkdir -p "$HOME/ds200-check"
cd "$HOME/ds200-check"
file=Anaconda3-2026.07-1-Linux-aarch64.sh
curl -fL "https://repo.anaconda.com/archive/$file" -o "$file"
sha256sum "$file"
```

Expected SHA-256 for aarch64:

`af2fd0025728a04408e0481d5668b92c53589cbfc66525a15119e6503742a04d`

**Stop if the download fails or the fingerprint differs.** Check all 64 characters against the official archive.
Only after a match, run this in the same terminal.

```bash
bash "$file"
```

1. Press Enter to read the license. Press Space to advance.
2. Type `yes` only if you accept the terms.
3. Press Enter to accept the default location, usually `/home/yourname/anaconda3`.
4. If that location already exists, stop. Return to Step 4.
5. Choose `yes` to initialize Conda for your shell. This updates the shell startup file.
6. Close this terminal and reopen Ubuntu. Continue with Step 6.

### Mac · Anaconda installer

For Apple silicon, `uname -m` should show `arm64` in a native terminal.
Open the [official installer archive](https://repo.anaconda.com/archive/).
Choose the **MacOSX-arm64.pkg** graphical installer. For an Intel Mac, check for a compatible x86_64 release.

1. Open the downloaded package. Follow **Continue → Agree → Install** if you accept the license.
2. Use the installer’s suggested location. Note the path.
3. Reopen Terminal and run the checks in Step 4. Skip installation if Conda already works.

## 6. Make Conda available in the shell

If `conda --version` works, skip the repair block.
Otherwise, substitute the actual installation folder from Step 4.

```bash
source "$HOME/anaconda3/etc/profile.d/conda.sh"
conda --version
conda info --base
```

This enables Conda in this terminal. For a permanent setup, run `conda init bash` in Bash
or `conda init zsh` in zsh. Reopen the terminal afterward.
For a Mac installation under `/opt/anaconda3`, source `/opt/anaconda3/etc/profile.d/conda.sh` instead.

**Optional.** To keep base from opening automatically in every new terminal:

```bash
conda config --set auto_activate_base false
```

This changes the user's Conda settings. Set the same option to `true` to reverse it.
It does not remove existing environments.

## 7. Create the course environment

First check `conda env list`. If `ds200` already exists, skip creation and activate it.
If school provides `environment.yml`, open its folder and run `conda env create -f environment.yml` instead.
Use the name under `name:` instead of `ds200` in all later steps. Do not commit a school environment or assignment to ClassKicki.

For independent practice, use the example below. **Python 3.12 is a practice choice.**
Use the course version when specified. Review package and channel terms before agreeing.

```bash
conda create -n ds200 python=3.12 numpy pandas matplotlib pytest
```

Review the package plan. Enter `y` to proceed if it looks right.
A new environment does not automatically inherit packages from base.

```bash
conda activate ds200
conda env list
cd "$HOME/ds200-check"
python where_python.py
python -c "import numpy, pandas, matplotlib, pytest; print(numpy.__version__, pandas.__version__)"
```

**Success:** the star is beside ds200, the Python path points into that environment,
and the last command prints two version numbers without an import error.

## 8. Connect VS Code

1. Open `ds200-check`. On Windows, confirm the **WSL: Ubuntu** indicator.
2. Install Microsoft's **Python** and **Python Debugger** extensions in the active environment.
3. Open `where_python.py`. Press Ctrl+Shift+P on Windows or Cmd+Shift+P on Mac.
4. Choose **Python: Select Interpreter**. Select **ds200**.
5. If missing, choose **Enter interpreter path**. Paste the Python path printed in Step 7.
6. Close old integrated terminals. Open **Terminal → New Terminal**.
7. Click **Run Python File**. Compare its Python path with Step 7.
8. Set a breakpoint on the first print line. Press F5 and select **Python File** if prompted.
9. Continue execution. The debugger and terminal should report the same Python path.

| Run | Python path to record |
|---|---|
| Original venv | |
| Conda terminal | |
| VS Code Run | |
| VS Code Debug | |

**Quick Check.** The terminal imports pandas successfully. Run reports `ModuleNotFoundError`. What should you compare first?

```text
My prediction:

What I observed:

```

## 9. Return to the original project

In the Conda terminal, run:

```bash
conda deactivate
printf 'conda=%s\n' "$CONDA_PREFIX"
```

If base is still active, deactivate it once more.
Reopen ClassKicki in its original window. Select its original venv interpreter.
Open a new terminal at the project root. Activate the venv as in Step 3 if needed.

```bash
python -c "import sys; print(sys.executable)"
git status --short
```

Compare the path with Step 3. Existing homework edits should still be there.

| Symptom | First check |
|---|---|
| `conda: command not found` | Check the installation folder and shell setup in Step 6. |
| `conda activate` asks for initialization | Initialize the current shell and reopen it. |
| `No such file or directory` | Run `pwd` and `ls -a`. Check the folder and filename. |
| Python points to Windows inside WSL | Reopen the Linux folder in a WSL window. |
| Two environment names appear | Open a clean terminal. Activate only the environment you need. |

**My notes**

| Check | My result |
|---|---|
| Shell and operating system | |
| Name of my course environment | |
| First error and how I checked it | |

**Exit check.** Open a new terminal, activate ds200, run the file and return to the original venv.
Explain why the path changes while the file stays the same.

<details>
<summary>Extra Reading</summary>

- [Anaconda Distribution · installers and SHA-256 checksums](https://repo.anaconda.com/archive/)
- [Conda · managing environments](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html)
- [VS Code · developing in WSL](https://code.visualstudio.com/docs/remote/wsl)
- [VS Code · Python environments](https://code.visualstudio.com/docs/python/environments)
- [Python · venv](https://docs.python.org/3/library/venv.html)
- [Debug Python in VS Code](../../exams/extra_vscode_debugger/1_student_lesson.md)

</details>
