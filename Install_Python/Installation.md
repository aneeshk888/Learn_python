# Python Local Development Setup Guide

## Why Install Python Locally?

For workshops and labs, you may use freeCodeCamp's Python editor. However, it's important to know how to install and run Python on your own computer for real-world development.

---

# Downloading Python

The easiest way to install Python on Windows and macOS is through the official Python website:

https://www.python.org/

Hover over **Downloads** and select the latest version available for your operating system.

---

# Installing Python on macOS

1. Go to https://www.python.org/
2. Hover over **Downloads**.
3. Click the latest Python version for macOS.
4. A `.pkg` installer will download automatically.
5. Open the installer and click **Continue**.
6. Continue through the setup wizard.
7. On the **Installation Type** screen, click **Install**.
8. Enter your password if prompted.
9. Wait for the installation to complete.
10. Open the newly created **Python** folder in Applications.
11. Double-click:

```text
Install Certificates.command
```

12. Allow the terminal process to finish.
13. Verify that messages similar to the following appear:

```text
Successfully installed certifi
update complete
```

14. Close the installer.

✅ Python is now installed.

---

# Installing Python on Windows

1. Visit https://www.python.org/
2. Hover over **Downloads**.
3. Click the latest Python version for Windows.
4. Download the Python Install Manager (`.msix` package).
5. Run the installer.
6. Click **Install**.
7. After installation, the following commands should be available:

```text
python
py
pymanager
```

8. If a Python runtime is not installed, running:

```bash
python
```

will automatically install one.

9. Optionally accept prompts to add Python aliases to your PATH.

✅ Python is now installed.

---

# Installing Python on Linux

Most Linux distributions already include Python.

Open a terminal and run:

```bash
python --version
```

or

```bash
python3 --version
```

If Python 3 is not installed:

- Visit https://www.python.org/
- Or use your distribution's recommended package manager method.

Examples:

Ubuntu/Debian:

```bash
sudo apt update
sudo apt install python3
```

Fedora:

```bash
sudo dnf install python3
```

---

# Verifying the Installation

Check the installed version:

```bash
python --version
```

or

```bash
python3 --version
```

Example output:

```text
Python 3.12.0
```

---

# Opening the Python Interpreter

Start the interactive Python shell:

```bash
python
```

or

```bash
python3
```

You should see:

```text
>>>
```

Example:

```python
>>> print("Hello, world!")
Hello, world!
>>>
```

---

# What Is a Terminal?

A terminal is a text-based interface used to interact with your operating system through commands.

Common terminals:

| Operating System | Terminal |
|-----------------|----------|
| macOS | Terminal |
| Windows | PowerShell, Command Prompt |
| Linux | GNOME Terminal, Konsole, etc. |

---

# Understanding `python` vs `python3`

Some systems may have both Python 2 and Python 3 installed.

Check which version is linked to `python`:

```bash
python --version
```

If you see:

```text
Python 2.7.x
```

use:

```bash
python3
```

instead.

Example:

```bash
python3 main.py
```

Python 2 is no longer supported and should not be used for new projects.

---

# Installing a Code Editor

Before writing Python applications, install a code editor or IDE.

## Recommended: VS Code

Download:

https://code.visualstudio.com/download

Supported on:

- Windows
- macOS
- Linux

## Other Popular Python IDEs

- PyCharm
- Spyder

---

# Creating Your First Python File

## Step 1: Open a Project Folder

In VS Code:

```text
File → Open Folder
```

Create a folder such as:

```text
python-projects
```

## Step 2: Create a Python File

In the VS Code Explorer:

1. Click **New File**
2. Create:

```text
main.py
```

The `.py` extension identifies the file as a Python script.

## Step 3: Add Code

```python
print("Hello, world!")
```

Save the file.

---

# Installing the VS Code Python Extension

## Method A: Using the VS Code UI

1. Open Extensions:

```text
Ctrl+Shift+X
```

or

```text
Cmd+Shift+X
```

2. Search for:

```text
Python
```

3. Find the extension published by Microsoft.
4. Click **Install**.

---

## Method B: Using the Terminal

Install via command line:

```bash
code --install-extension ms-python.python
```

If the `code` command isn't available on macOS:

1. Open Command Palette.
2. Run:

```text
Shell Command: Install 'code' command in PATH
```

3. Restart your terminal.

---

# Selecting a Python Interpreter in VS Code

After installing Python:

1. Open a `.py` file.
2. Open the Command Palette:

```text
Ctrl+Shift+P
```

Windows/Linux

or

```text
Cmd+Shift+P
```

macOS

3. Search for:

```text
Python: Select Interpreter
```

4. Select an installed Python 3 interpreter.

VS Code will now use that Python installation.

---

# Running Python Scripts

## Option 1: Run Button

Click the ▶ Run button in the upper-right corner of VS Code.

VS Code will open a terminal and execute your script.

Output:

```text
Hello, world!
```

---

## Option 2: Run from Terminal

Navigate to your project folder:

```bash
cd python-projects
```

Run:

```bash
python main.py
```

or

```bash
python3 main.py
```

Output:

```text
Hello, world!
```

---

# Using the Python Interactive Shell (REPL)

Start Python:

```bash
python
```

or

```bash
python3
```

You'll see:

```text
>>>
```

Enter commands:

```python
>>> print("Hello, world!")
Hello, world!
```

Python returns to:

```text
>>>
```

allowing you to continue entering commands.

---

# What Is REPL?

REPL stands for:

- **Read**
- **Evaluate**
- **Print**
- **Loop**

Python:

1. Reads your input
2. Evaluates it
3. Prints the result
4. Loops back for the next command

Example:

```python
>>> 5 + 5
10

>>> "Python".upper()
'PYTHON'
```

---

# Quick Reference

## Check Python Version

```bash
python --version
```

or

```bash
python3 --version
```

## Start Python Shell

```bash
python
```

## Run a Python Script

```bash
python main.py
```

or

```bash
python3 main.py
```

## Navigate to a Folder

```bash
cd folder-name
```

## Install VS Code Python Extension

```bash
code --install-extension ms-python.python
```

---

# Summary

- Install Python from https://www.python.org/
- Verify installation using `python --version`
- Use VS Code, PyCharm, or Spyder for development
- Create `.py` files for Python scripts
- Run scripts using:
  ```bash
  python main.py
  ```
- Use the interactive shell for experimentation:
  ```bash
  python
  ```
- Remember that some systems require `python3` instead of `python`

Happy coding! 🐍
