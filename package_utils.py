import subprocess

class Package:
    """
    Package object that keeps track of
    the size and information about pacman packages
    """

    def __init__(self, name, human_readable_size=None, version=None):
        self.name = name
        self.human_readable_size = human_readable_size
        self.version  = version

    def estimate_true_size(self):
        """
        Estimates a numerical value for the size
        based on the human_readable_size string.
        """
        pass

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
    

