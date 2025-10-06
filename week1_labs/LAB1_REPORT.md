# Lab 1 Report: Environment Setup and Python Basics

**Student Name:** [Francisca Louise Biares]
**Student ID:** [231002388]
**Section:** [BSCS-3B]
**Date:** [September 23, 2025]

## Environment Setup

### Python Installation
- **Python Version:** [e.g., 3.11.5]
- **Installation Issues:** [Describe any problems and solutions]
- **Virtual Environment Created:** ✅ cccs106_env_lastname

### VS Code Configuration
- **VS Code Version:** [e.g., 1.82.0]
- **Python Extension:** ✅ Installed and configured
- **Interpreter:** ✅ Set to cccs106_env_lastname/Scripts/python.exe

### Package Installation
- **Flet Version:** 0.28.3
- **Other Packages:** [List any additional packages]

## Programs Created

### 1. hello_world.py
- **Status:** ✅ Completed
- **Features:** Student info display, age calculation, system info
- **Notes:** [Any challenges or observations]

### 2. basic_calculator.py
- **Status:** ✅ Completed
- **Features:** Basic arithmetic, error handling, min/max calculation
- **Notes:** [Any challenges or observations]

During the setup process, one difficulty I encountered was configuring the virtual environment in VS Code. At first, the IDE did not detect the correct Python interpreter from the virtual environment I created. To solve this, I used the Command Palette in VS Code to manually select the interpreter located in the Scripts folder of my virtual environment. Another challenge occurred while installing the flet package, as the installation failed due to missing dependencies. I resolved it by upgrading pip using the command python -m pip install --upgrade pip before reinstalling the package. In terms of coding, I initially had trouble handling user input in basic_calculator.py, particularly when users entered non-numeric values. I addressed this by adding try-except blocks to catch ValueError exceptions, which made the program more stable. These issues helped me become more comfortable with debugging and improved my understanding of development tools and error handling in Python.

[Describe any difficulties you encountered and how you solved them]

Learning Python, exploring development environments, and understanding core programming concepts has been a rewarding journey. Python’s simple and readable syntax made it easier to grasp fundamental programming structures such as variables, loops, conditionals, functions, and data types like lists and dictionaries. As I progressed, I also learned about more advanced topics like object-oriented programming and using libraries to extend Python’s functionality. Alongside the language itself, I became familiar with different development environments, including IDEs like VS Code and PyCharm, which provided useful tools like code completion, debugging, and version control integration. I also learned how to use command-line tools and virtual environments to manage packages and dependencies, which is essential for working on real-world projects. Through this process, I developed critical problem-solving skills such as breaking tasks into smaller steps, planning logical solutions, and debugging errors effectively. I also gained an appreciation for writing clean, maintainable code and using tools like Git for version control. Overall, this experience has helped me build a strong foundation not only in Python but also in how to think like a programmer and approach challenges methodically.


[Reflect on what you learned about Python, development environments, and programming]

![alt text](<lab1_screenshots/week 1/basic_calculator_output.png>)
![alt text](<lab1_screenshots/week 1/hello_world_output.png>)

[Include screenshots as specified in deliverables]