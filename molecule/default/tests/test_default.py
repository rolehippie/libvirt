import os
import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ["MOLECULE_INVENTORY_FILE"]
).get_hosts("all")


def test_is_installed(host):
    arch = "arm" if host.system_info.arch in ["aarch64", "arm64"] else "x86"
    pkg = host.package("qemu-system-" + arch)
    assert pkg.is_installed
