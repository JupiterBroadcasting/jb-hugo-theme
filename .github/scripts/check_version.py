"""Usage: check_version.py VERSION [LATEST]

Exits 1 unless VERSION is v-prefixed SemVer 2.0.0 and, if LATEST is given, newer than it."""
import re
import sys

# https://semver.org/#is-there-a-suggested-regular-expression-regex-to-check-a-semver-string
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-((?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0|[1-9]\d*|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?"
    r"(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$"
)


def core(version):
    m = SEMVER.fullmatch(version[1:]) if version.startswith("v") else None
    if not m:
        raise ValueError(f"{version!r} is not a vMAJOR.MINOR.PATCH SemVer tag (e.g. v1.2.3, v1.2.3-rc.1)")
    return tuple(int(n) for n in m.groups()[:3])


def check(version, latest=None):
    new = core(version)
    # GitHub's latest release is never a pre-release, so comparing cores is full SemVer precedence:
    # v1.1.0-rc.1 > v1.0.0 but v1.0.0-rc.1 < v1.0.0
    if latest and new <= core(latest):
        raise ValueError(f"{version} is not newer than the latest release {latest}")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    try:
        check(*sys.argv[1:])
    except ValueError as e:
        sys.exit(f"error: {e}")
