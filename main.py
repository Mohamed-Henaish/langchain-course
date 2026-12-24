import os

from dotenv import load_dotenv

load_dotenv()  # take environment variables from .env to system.


def main():
    print("Hello from langchain-course-project!")
    print(os.environ.get("GOOGLE_API_KEY"))


if __name__ == "__main__":
    main()
