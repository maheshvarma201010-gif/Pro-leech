# This file is a part of hemanth-WZML (github.com/hemanth/hemanth-WZML)

def get_version() -> str:
    MAJOR = "1"
    MINOR = "0"
    PATCH = "3"
    return f"v{MAJOR}.{MINOR}.{PATCH}"

if __name__ == "__main__":
    print(get_version())
