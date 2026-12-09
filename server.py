from mcp.server import MCPServer

mcp = MCPServer("Engineering Assistant")


@mcp.tool()
def add_numbers(a: int, b: int) -> int:


    return a + b


@mcp.tool()
def calculate_average(marks: list[float]) -> float:


    if len(marks) == 0:
        return 0

    return sum(marks) / len(marks)


@mcp.tool()
def is_prime(n: int) -> bool:

    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):

        if n % i == 0:
            return False

    return True


@mcp.tool()
def engineering_info(topic: str) -> str:

    information = {
        "iot": "IoT connects physical devices to networks.",
        "robotics": "Robotics combines mechanical engineering, electronics and programming.",
        "arduino": "Arduino is a microcontroller development platform."
    }

    return information.get(topic.lower(), "Topic not found.")


if __name__ == "__main__":
    mcp.run()