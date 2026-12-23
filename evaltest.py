
def execute_action(action):

    if action["tool"] == "calculate":
        return {"result": eval(action["expression"])}

    return {"error": "Unknown tool"}


# Test
action = {
    "tool": "calculate",
    "expression": "10 + 20 * 5"
}

result = execute_action(action)

print(result)

action2 = {
    "tool": "calculate",
    "expression": "__import__('os').getcwd()"
}

print(execute_action(action2))