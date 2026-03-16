"""
Python script to show the largest packages
your installed using pacman.
"""
import package_utils

def fetch_and_sort(all_packages=False):
    """
    Fetches a detailed list of all apps you installed using pacman,
    and prints it to stdout directly.
    @params:
    all_packages: If set to True, fetches all packages installed using pacman.
                If set to False (default), fetches packages explicitly installed by the user.

    @returns: None
    """
    packages = package_utils.fetch_packages()
    packages.sort(reverse=True)
    longest_name_length = 0
    longest_size_length = 0
    for package in packages:
        full_name = f"{package.name} v{package.version}"
        if len(full_name) > longest_name_length:
            longest_name_length = len(full_name)

        if len(package.human_readable_size) > longest_size_length:
            longest_size_length = len(package.human_readable_size)
    longest_name_length += 2
    longest_size_length += 2
    longest_size_length = max(8, longest_size_length)

    print("_" * (longest_name_length + longest_size_length + 3))
    print("|" + "Name".center(longest_name_length) + "|" + "Size".center(longest_size_length) + "|")
    print("_" * (longest_name_length + longest_size_length + 3))
    
    for package in packages:
        full_name = f"{package.name} v{package.version}"
        print("|" + full_name.center(longest_name_length) + "|" + package.human_readable_size.center(longest_size_length) + "|")
    print("_" * (longest_name_length + longest_size_length + 3))

if __name__ == "__main__":
    fetch_and_sort()