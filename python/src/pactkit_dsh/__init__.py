"""PactKit DSH — thin adapter for DeepSeek Harness."""

from pactkit import __version__  # noqa: F401
from pactkit.commit_gate import declare_no_enforcement_channel

# Import for its side effect: the deployer module registers itself under the
# `dsh` name, and completing that registration is what makes
# `get_profile("dsh")` answer. Importing this package IS the availability
# signal — an uninstalled adapter cannot register, so `--format all` never
# deploys a host that is not there.
from pactkit_dsh.deployer import DshDeployer  # noqa: F401

# The separately installed JavaScript plugin has its own tools/pre-execute hook.
# This Python package does not install or register a Core-owned host channel.
declare_no_enforcement_channel(
    "dsh",
    "The Python adapter installs no Core-managed channel; DSH pre-tool interception "
    "requires the separately installed JavaScript plugin.",
)

__all__ = ["DshDeployer"]
