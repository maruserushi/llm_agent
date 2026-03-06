from functions.write_file import write_file

testcases = {
    "one": {
        "working_dir": "calculator",
        "file": "lorem.txt",
        "content": "wait, this isn't lorem ipsum",
    },
    "two": {
        "working_dir": "calculator",
        "file": "pkg/morelorem.txt",
        "content": "lorem ipsum dolor sit amet",
    },
    "three": {
        "working_dir": "calculator",
        "file": "/tmp/temp.txt",
        "content": "this should not be allowed",
    },
}

for test in testcases:
    result = write_file(testcases[test]["working_dir"], testcases[test]["file"],testcases[test]["content"])
    print(result)
