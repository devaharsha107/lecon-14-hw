def shutdown(command):
    if command.lower() == "yes":
        return "Shutting down..."
    elif command.lower() == "no":
        return "Shutdown cancelled."
    else:
        return "Invalid input. Please enter 'yes' or 'no'."

# Example usage
user_input = input("Do you want to shutdown? (yes/no): ")
print(shutdown(user_input))
