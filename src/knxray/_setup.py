import subprocess


def _run(cmd: list[str]) -> None:
    subprocess.run(cmd, check=True)


def setup(global_flag: bool = False) -> None:
    scope = ["--global"] if global_flag else []

    _run(["git", "config", *scope, "diff.knxray.textconv", "knxray show"])
    _run(["git", "config", *scope, "diff.knxray.cachetextconv", "true"])

    if not global_flag:
        gitattributes = ".gitattributes"
        line = "*.knxproj diff=knxray"
        try:
            with open(gitattributes) as f:
                content = f.read()
        except FileNotFoundError:
            content = ""
        if line in content.splitlines():
            return
        with open(gitattributes, "a") as f:
            if content and not content.endswith("\n"):
                f.write("\n")
            f.write(line + "\n")
        print(f"Updated {gitattributes}")

    scope_label = "global" if global_flag else "local"
    print(f"Configured git textconv driver ({scope_label}): *.knxproj → knxray show")
