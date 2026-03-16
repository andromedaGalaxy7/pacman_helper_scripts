import subprocess

class Package:
    """
    Package object that keeps track of
    the size and information about pacman packages
    """

    def __init__(self, name, human_readable_size=None, version=None, info=None):
        self.name = name
        self.human_readable_size = human_readable_size
        self.version  = version
        self.info = info
        self.numerical_size = 0

    def estimate_true_size(self):
        """
        Estimates a numerical value for the size
        based on the human_readable_size string.
        """
        if not self.human_readable_size:
            self.numerical_size = 0
            return
        size_and_unit = self.human_readable_size.split(" ")
        size = float(size_and_unit[0])   
        unit = size_and_unit[1].lower()
        if unit == "b":
            size = int(size)
        elif unit == "kib":
            size = int(size * 1024)
        elif unit == "mib":
            size = int(size * 1024 * 1024)
        elif unit == "gib":
            size = int(size * 1024 * 1024 * 1024)
        elif unit == "tib":
            size = int(size * 1024 * 1024 * 1024 * 1024)
        else:
            # Yes, the highest unit it handles is petabytes.
            size = int(size * 1024 * 1024 * 1024 * 1024 * 1024)        
        self.numerical_size = size

    def __repr__(self):
        output = "Package: " + self.name
        if self.version:
            output += f" v{self.version}"
        if self.human_readable_size:
            output += f" | Size: {self.human_readable_size}"
        return output

    def __str__(self):
        output = self.name
        if self.version:
            output += f"\n\tVersion: {self.version}"
        if self.human_readable_size:
            output += f"\n\tSize: {self.human_readable_size}"
        if self.info:
            output += f"\n\tInfo: {self.info}"
        output += "\n"
        return output

    def __lt__(self, second_package):
        if self.numerical_size < second_package.numerical_size:
            return True
        return False

def fetch_packages(all_packages=False) -> List[Package]:
    """
    Fetches a detailed list of all apps you installed using pacman, as Package objects.
    @params:
    all_packages: If set to True, fetches all packages installed using pacman.
                If set to False (default), fetches packages explicitly installed by the user.

    @returns: A list of packages
    """
    flags = "-Qi" if all_packages else "-Qei"
    output = subprocess.run(["pacman", flags], capture_output=True, check=True)
    text_output = output.stdout.decode()

    packages = []
    lines = text_output.split("\n")
    previous_package = None

    for original_line in lines:
        line = original_line.replace(" ", "")
        if ":" in line:
            key_val = line.split(":")
            key = key_val[0].lower()
            val = key_val[1].lower()
            
            if key == "name":
                if previous_package:
                    packages.append(previous_package)
                previous_package = Package(val)
            elif key == "version":
                previous_package.version = val
            elif key == "installedsize":
                previous_package.human_readable_size = original_line.split(":")[-1].strip(" ")
                previous_package.estimate_true_size()
            elif key == "description":
                previous_package.info = original_line.split(":")[-1].strip(" ")
    
    if previous_package:
        packages.append(previous_package)
    
    return packages

if __name__ == "__main__":
    packages = fetch_packages()
    for package in packages:
        print(package)