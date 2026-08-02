import os
from smolagents import CodeAgent, LiteLLMModel, tool

@tool
def add(a: int, b: int) -> int:
    """Add two integers.
    Args:
        a: first integer
        b: second integer
    """
    return a + b

@tool
def write_file(path: str, content: str) -> str:
    """Write content to a file on disk.
    Args:
        path: file path to write to
        content: full text content to write
    """
    with open(path, "w") as f:
        f.write(content)
    return f"wrote {path}"

@tool
def run_tests(path: str) -> str:
    """Run pytest on a file and return output.
    Args:
        path: path to the test file to run
    """
    import subprocess
    r = subprocess.run(["pytest", path, "-q"], capture_output=True, text=True)
    return r.stdout + r.stderr

def main():
    model = LiteLLMModel(
        model_id="gemini/gemini-2.5-flash",
        api_key=os.environ["GEMINI_API_KEY"],
    )
    agent = CodeAgent(tools=[add, write_file, run_tests], model=model, max_steps=8)
    agent.run(
        "Write a Python module fibonacci.py with a function fib(n) returning "
        "the nth Fibonacci number (0-indexed, fib(0)=0, fib(1)=1). Then write "
        "test_fibonacci.py with 5 test cases and run it until the tests pass."
    )

if __name__ == "__main__":
    main()
