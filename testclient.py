import asyncio

from mcp import Client

from server import mcp


async def main():

    async with Client(mcp) as client:

        while True:


            print("          ENGINEERING ASSISTANT")


            print("\nWhat would you like to do?\n")

            print("1. Add two numbers")
            print("2. Calculate average marks")
            print("3. Check whether a number is prime")
            print("4. Learn about engineering topics")
            print("5. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":

                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))

                result = await client.call_tool(
                    "add_numbers",
                    {"a": a, "b": b}
                )

                print("Result:", result.content[0].text)

            elif choice == "2":

                marks = input("Enter marks separated by commas: ")

                marks = [float(x.strip()) for x in marks.split(",")]

                result = await client.call_tool(
                    "calculate_average",
                    {"marks": marks}
                )

                print("Average:", result.content[0].text)

            elif choice == "3":

                number = int(input("Enter a number: "))

                result = await client.call_tool(
                    "is_prime",
                    {"n": number}
                )

                print("Result:", result.content[0].text)

            elif choice == "4":

                print("\nEngineering Topics")

                print("1. IoT")
                print("2. Robotics")
                print("3. Arduino")

                topic_choice = input("\nChoose a topic: ")

                topics = {
                    "1": "iot",
                    "2": "robotics",
                    "3": "arduino"
                }

                topic = topics.get(topic_choice)

                if topic is None:
                    print("Invalid topic selection.")
                    continue

                result = await client.call_tool(
                    "engineering_info",
                    {"topic": topic}
                )

                print("\n", result.content[0].text)

            elif choice == "5":

                print("\nThank you for using Engineering Assistant!")
                break

            else:

                print("\nInvalid choice. Please try again.")


asyncio.run(main())