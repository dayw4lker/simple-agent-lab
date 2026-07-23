from agent import SimpleAgent

def main() -> None:
    agent = SimpleAgent()

    print("Simple Agent v1")
    print("Type 'exit' to quit.")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        response = agent.run(user_input)
        print(f"Agent: {response}")

if __name__ == "__main__":
    main()