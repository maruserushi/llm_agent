from functions.get_files_info import get_files_info

testcases = {
    "one": {
        "working_dir": "calculator",
        "dir": ".",
    },
    "two": {
        "working_dir": "calculator",
        "dir": "pkg",
    },
    "three": {
        "working_dir": "calculator",
        "dir": "/bin",
    },
    "four": {
        "working_dir": "calculator",
        "dir": "../",
    },
}

for test in testcases:
    result = get_files_info(testcases[test]["working_dir"], testcases[test]["dir"])
    print(f"Result for '{testcases[test]["dir"]}' directory:\n{result}")
