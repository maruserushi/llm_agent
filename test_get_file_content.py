from functions.get_file_content import get_file_content

testcases = {
    "two": {
        "working_dir": "calculator",
        "file": "main.py",
    },
    "three": {
        "working_dir": "calculator",
        "file": "pkg/calculator.py",
    },
    "four": {
        "working_dir": "calculator",
        "file": "/bin/cat",
    },
    "five": {
        "working_dir": "calculator",
        "file": "pkg/does_not_exist.py",
    },
}

for test in testcases:
    result = get_file_content(testcases[test]["working_dir"], testcases[test]["file"])
    print(result)
