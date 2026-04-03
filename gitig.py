#!/usr/bin/env python3
"""gitig - .gitignore generator for languages and frameworks.

Usage:
    gitig python                    # Python .gitignore
    gitig node rust                 # combined Node + Rust
    gitig list                      # list available templates
    gitig python --append           # append to existing .gitignore
    gitig python -o .gitignore      # write to file
"""
import argparse
import sys

TEMPLATES = {
    "python": """__pycache__/
*.py[cod]
*$py.class
*.egg-info/
dist/
build/
*.egg
.eggs/
*.so
.venv/
venv/
env/
.env
.mypy_cache/
.pytest_cache/
.ruff_cache/
.coverage
htmlcov/
*.whl
.uv/""",

    "node": """node_modules/
dist/
build/
.next/
.nuxt/
.output/
*.tsbuildinfo
.env
.env.local
.env*.local
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*
coverage/
.cache/""",

    "rust": """target/
Cargo.lock
*.pdb
*.dSYM/""",

    "go": """bin/
*.exe
*.exe~
*.dll
*.so
*.dylib
*.test
*.out
vendor/
go.sum""",

    "java": """*.class
*.jar
*.war
*.ear
target/
.gradle/
build/
.settings/
.classpath
.project
*.iml
.idea/
out/""",

    "c": """*.o
*.obj
*.so
*.dylib
*.dll
*.exe
*.out
*.a
*.lib
*.dSYM/
build/
cmake-build-*/
CMakeFiles/
CMakeCache.txt""",

    "swift": """.build/
Packages/
Package.resolved
*.xcodeproj/
xcuserdata/
DerivedData/
.swiftpm/
*.playground/""",

    "macos": """.DS_Store
.AppleDouble
.LSOverride
._*
.Spotlight-V100
.Trashes
.fseventsd
.TemporaryItems""",

    "linux": """*~
.fuse_hidden*
.directory
.Trash-*
.nfs*""",

    "windows": """Thumbs.db
ehthumbs.db
Desktop.ini
$RECYCLE.BIN/
*.lnk""",

    "ide": """.idea/
.vscode/
*.swp
*.swo
*~
.project
.classpath
.settings/
*.sublime-project
*.sublime-workspace
.vim/
tags""",

    "docker": """docker-compose.override.yml
.dockerignore""",

    "terraform": """.terraform/
*.tfstate
*.tfstate.*
crash.log
*.tfvars
override.tf
override.tf.json
*_override.tf
*_override.tf.json""",

    "ruby": """*.gem
*.rbc
/.config
/coverage/
/InstalledFiles
/pkg/
/spec/reports/
/test/tmp/
/test/version_tmp/
/tmp/
.bundle/
vendor/bundle
Gemfile.lock""",

    "dotnet": """bin/
obj/
*.user
*.suo
*.cache
*.dll
packages/
*.nupkg
.vs/""",

    "flutter": """.dart_tool/
.packages
build/
.flutter-plugins
.flutter-plugins-dependencies
*.iml""",

    "latex": """*.aux
*.log
*.toc
*.out
*.synctex.gz
*.fls
*.fdb_latexmk
*.bbl
*.blg""",

    "data": """*.csv
*.sqlite
*.db
*.parquet
*.h5
*.hdf5
*.pkl
*.pickle""",
}


def cmd_generate(args):
    parts = []
    for name in args.templates:
        name = name.lower()
        if name not in TEMPLATES:
            print(f"Warning: unknown template '{name}', skipping", file=sys.stderr)
            continue
        parts.append(f"# === {name.upper()} ===")
        parts.append(TEMPLATES[name].strip())
        parts.append("")

    output = "\n".join(parts)

    if args.output:
        mode = "a" if args.append else "w"
        with open(args.output, mode) as f:
            if args.append:
                f.write(f"\n{output}\n")
            else:
                f.write(output + "\n")
        print(f"  {'Appended to' if args.append else 'Wrote'} {args.output}")
    else:
        print(output)


def cmd_list(args):
    print(f"  Available templates ({len(TEMPLATES)}):")
    for name in sorted(TEMPLATES):
        lines = TEMPLATES[name].strip().count('\n') + 1
        print(f"    {name:>12s}  ({lines} rules)")


def main():
    parser = argparse.ArgumentParser(description=".gitignore generator")
    parser.add_argument("templates", nargs="*", help="Template names (or 'list')")
    parser.add_argument("-o", "--output", help="Output file")
    parser.add_argument("--append", action="store_true")

    args = parser.parse_args()
    if args.templates and args.templates[0] == "list":
        cmd_list(args)
    elif args.templates:
        cmd_generate(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
