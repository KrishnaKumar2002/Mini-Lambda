import subprocess
from pathlib import Path


class TapNetwork:
    def __init__(self, ifname: str = "fc-tap0", address: str = "172.16.0.1/24"):
        self.ifname = ifname
        self.address = address

    def create(self) -> None:
        subprocess.run(["sudo", "ip", "tuntap", "add", "dev", self.ifname, "mode", "tap"], check=True)
        subprocess.run(["sudo", "ip", "link", "set", self.ifname, "up"], check=True)
        subprocess.run(["sudo", "ip", "addr", "add", self.address, "dev", self.ifname], check=True)

    def destroy(self) -> None:
        subprocess.run(["sudo", "ip", "link", "del", self.ifname], check=True)
