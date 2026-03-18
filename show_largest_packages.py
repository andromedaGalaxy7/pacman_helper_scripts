"""
Python script to show the largest packages
your installed using pacman.
"""
import package_utils

UNITS = ["B", "KiB", "MiB", "GiB", "TiB", "PiB"]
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
    total_size = 0
    for package in packages:
        full_name = f"{package.name} v{package.version}"
        if len(full_name) > longest_name_length:
            longest_name_length = len(full_name)

        if len(package.human_readable_size) > longest_size_length:
            longest_size_length = len(package.human_readable_size)

        total_size += package.numerical_size
    
    # number of packages
    num_of_packages = len(packages)
    num_of_digits = len(str(num_of_packages))
    
    # Calculate total size
    human_readable_total_size = ""
    for i in range(len(UNITS)):
        divident = total_size / (1024 ** i)
        if divident < 1024 or (i+1) == len(UNITS):
            human_readable_total_size += f"{divident:.2f} {UNITS[i]}"
            break
    
    longest_name_length += 2
    longest_size_length += 2
    longest_counter_length = num_of_digits + 2
    longest_size_length = max(8, longest_size_length)

    print("_" * (longest_counter_length + longest_name_length + longest_size_length + 4))
    print("|" + "SN".center(longest_counter_length) + "|" + "Name".center(longest_name_length) + "|" + "Size".center(longest_size_length) + "|")
    print("_" * (longest_counter_length + longest_name_length + longest_size_length + 4))
    
    for i, package in enumerate(packages):
        full_name = f"{package.name} v{package.version}"
        print("|" +
            str(i+1).center(longest_counter_length) + 
            "|" +
            full_name.center(longest_name_length) +
            "|" +
            package.human_readable_size.center(longest_size_length) +
            "|")
    print("_" * (longest_counter_length + longest_name_length + longest_size_length + 4))
    print("|" +
            str(num_of_packages).center(longest_counter_length) + 
            "|" +
            "Total".center(longest_name_length) +
            "|" +
            human_readable_total_size.center(longest_size_length) +
            "|")
    print("_" * (longest_counter_length + longest_name_length + longest_size_length + 4))

if __name__ == "__main__":
    fetch_and_sort()