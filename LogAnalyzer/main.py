from app.controller import AgentController


def main():
    print("=== C++ Log Analysis Agent ===")
    print("Paste your log below (end with empty line):\n")

    lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)

    log_text = "\n".join(lines)

    controller = AgentController()
    result = controller.run(log_text)

    print("\n--- ANALYSIS REPORT ---")
    for key, value in result.items():
        print(f"{key}: {value}")
    print("-------------------------")


if __name__ == "__main__":
    main()