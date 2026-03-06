from functions.run_python_file import run_python_file

testcases = {
    "one": {
        "working_dir": "calculator",
        "file": "main.py",
        "args": "",
    },
    "two": {
        "working_dir": "calculator",
        "file": "main.py",
        "args": ["3 + 5"],
    },
    "three": {
        "working_dir": "calculator",
        "file": "tests.py",
        "args": "",
    },
    "four": {
        "working_dir": "calculator",
        "file": "../main.py",
        "args": "",
    },
    "five": {
        "working_dir": "calculator",
        "file": "nonexistent.py",
        "args": "",
    },
    "six": {
        "working_dir": "calculator",
        "file": "lorem.txt",
        "args": "",
    },
}

for test in testcases:
    if testcases[test]["args"] == "":
        result = run_python_file(testcases[test]["working_dir"], testcases[test]["file"])
    else:
        result = run_python_file(testcases[test]["working_dir"], testcases[test]["file"], testcases[test]["args"])
    print(result)
