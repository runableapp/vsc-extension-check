import subprocess

BAD_LIST_FILE = "bad-vsc-extensions.txt"

def get_installed_extensions():
    """Return dict {extension_id: version} for all installed VS Code extensions."""
    result = subprocess.run(
        [r"C:\Users\<USER>\AppData\Local\Programs\Microsoft VS Code\bin\code.cmd", "--list-extensions", "--show-versions"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    installed = {}
    for line in result.stdout.strip().splitlines():
        if "@" in line:
            ext, version = line.strip().split("@", 1)
            installed[ext] = version
    return installed


def read_bad_list(filepath):
    """Read list of bad extensions from file and return list of (ext_id, version)."""
    bad = []
    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line or "@" not in line:
                continue
            ext, version = line.split("@", 1)
            bad.append((ext, version))
    return bad


def main():
    installed = get_installed_extensions()
    bad_list = read_bad_list(BAD_LIST_FILE)

    # Lists to collect results
    exact_matches = []
    name_matches = set()

    # Check each bad extension
    for ext_id, bad_ver in bad_list:
        if ext_id in installed:
            name_matches.add(f"{ext_id}@{installed[ext_id]}")
            if installed[ext_id] == bad_ver:
                exact_matches.append(f"{ext_id}@{bad_ver}")

    # Print results
    print("\n=== 🔍 Installed Exact Matches (name + version) ===")
    if exact_matches:
        for e in exact_matches:
            print(f"✅ {e}")
    else:
        print("No exact version matches found.")

    print("\n=== ⚠️ Installed by Name (any version) ===")
    if name_matches:
        for e in sorted(name_matches):
            print(f"⚠️ {e}")
    else:
        print("No extensions from the list are installed.")

if __name__ == "__main__":
    main()
