def main():
    # Some sample data to print
    user_info = {
        "name": "Dheeraj",
        "role": "Developer",
        "projects": ["Tic-Tac-Toe", "Neon Bouncing Ball"]
    }
    
    print("=== User Profile ===")
    print(f"Name: {user_info['name']}")
    print(f"Role: {user_info['role']}")
    print("Recent Projects:")
    
    for project in user_info['projects']:
        print(f" - {project}")

if __name__ == "__main__":
    main()
