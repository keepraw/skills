"""Read-only hints for a UI review. No project imports, package execution or network."""
import argparse
import json
import os
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("root", type=Path, help="Project or workspace root")
parser.add_argument("--scope", default=".", help="Optional app directory relative to root")
parser.add_argument("--find", default="", help="Literal component or import name, case insensitive")
args = parser.parse_args()
root = args.root.resolve()
scope = (root / args.scope).resolve()
if not scope.is_dir() or (root != scope and root not in scope.parents):
    parser.error("Choose a directory inside the project root")
skip = set(""".git .hg .svn node_modules .venv venv .yarn .pnpm-store .cache .output out
.next .nuxt .svelte-kit .angular .turbo dist build coverage bin obj target vendor .gradle
DerivedData .dart_tool __pycache__ .idea .vscode .codex .agents playwright-report test-results""".split())
metadata = set("""AGENTS.md package.json pnpm-workspace.yaml pnpm-lock.yaml package-lock.json
npm-shrinkwrap.json yarn.lock bun.lock bun.lockb deno.json deno.jsonc deno.lock
components.json angular.json pubspec.yaml pubspec.lock Directory.Packages.props
Directory.Build.props Package.swift Podfile build.gradle build.gradle.kts Cargo.toml""".split())
extensions = set(""".tsx .jsx .mjs .ts .js .vue .svelte .astro .html .htm .razor .css .scss
.less .xaml .dart .kt .swift .hbs .jinja .jinja2 .twig .php .cshtml .erb .ejs .mdx""".split())
rules = {
    "Keepraw": r"(?<![\w-])kr-(?:ui|table|dialog|button|alert|input|nav)\b|--kr-(?:space|color|font)-|KeeprawTheme\.xaml|KrSurfaceBrush",
    "dialog": r"showModal\(|<dialog\b|\b(?:AlertDialog|Dialog|Modal|ContentDialog|ConfirmProvider)\b|role=[\"'](?:alert)?dialog",
    "forms": r"\b(?:Combobox|ComboBox|DatePicker|DayPicker|useForm|OTPInput|useDropzone|FileUpload|AutoSuggestBox)\b|type=[\"'](?:date|file)",
    "tables": r"<table\b|\b(?:DataTable|DataGrid|useReactTable|useVueTable|useVirtualizer|ListView)\b",
    "menus": r"\b(?:Popover|Tooltip|Menu|DropdownMenu|Tabs|TabView|Command|useFloating)\b|\bpopover=|role=[\"']tablist",
    "feedback": r"\b(?:ToastProvider|useToast|Toaster|toast|Snackbar|InfoBar)\b|aria-live=",
    "drag/display": r"\b(?:DndContext|DragDropProvider|useSortable|useEmblaCarousel|NumberFlow|echarts|Chart)\b|\bdraggable=",
}
patterns = {k: re.compile(v) for k, v in rules.items()}
if args.find:
    patterns["requested"] = re.compile(re.escape(args.find), re.I)
groups = {}
def add(category, location):
    groups.setdefault(category, []).append(location)

def read(path):
    try:
        if path.stat().st_size > 600_000:
            add("size skipped", rel(path))
            return ""
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        add("unreadable", rel(path))
        return ""

def rel(path):
    return path.relative_to(root).as_posix()

def manifest(path):
    if path.name != "package.json":
        add("project files", rel(path))
        return
    try:
        data = json.loads(read(path))
        if not isinstance(data, dict):
            raise ValueError()
    except ValueError:
        add("invalid or unread package.json", rel(path))
        return
    manager = data.get("packageManager", "")
    manager = manager if isinstance(manager, str) and re.fullmatch(r"[\w.@+-]{1,80}", manager) else "check lock"
    print(f"{rel(path)} [{manager}]")
    for field in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
        values = data.get(field)
        if not isinstance(values, dict) or not values:
            continue
        def describe(name):
            spec = str(values[name])
            plain = re.fullmatch(r"[\d .~^<>=|*x-]{1,32}", spec)
            return name + ("@" + spec if plain else "")
        shown = sorted(values)
        if args.find:
            shown.sort(key=lambda n: args.find.lower() not in n.lower())
        print(f"  {field} ({len(shown)}) " + " ".join(map(describe, shown[:55])) +
              (" … inspect manifest" if len(shown)>55 else ""))

def special(path):
    return (path.name in metadata or path.suffix in (".csproj", ".fsproj", ".vcxproj") or
            path.name.startswith(("playwright.config.", "vitest.config.", "cypress.config.", "tailwind.config.", "vite.config.", "next.config.")))

here = scope
while here != root:
    here = here.parent
    for item in sorted(here.iterdir()):
        if special(item) and not item.is_symlink() and item.is_file():
            manifest(item)
count = 0
def walk_error(exc):
    add("directory error", str(exc.filename))
for folder, subdirs, files in os.walk(scope, onerror=walk_error, followlinks=False):
    base = Path(folder)
    subdirs[:] = sorted(d for d in subdirs if d not in skip and not d.startswith(".") and not (base/d).is_symlink())
    for name in sorted(files):
        path = base / name
        if path.is_symlink() or not path.is_file() or name.startswith(".env"):
            continue
        if special(path):
            manifest(path)
            continue
        if name in ("theme.css", "components.css", "KeeprawTheme.xaml", "KeeprawFlushInput.xaml") or (name=="VERSION" and "keepraw" in rel(path).lower()):
            add("design files", rel(path))
        if path.suffix.lower() not in extensions or name.endswith((".min.js",".min.css",".d.ts",".bundle.js")):
            continue
        if re.search(r"(^|/)(ui|shared|components|design-system)/", rel(path), re.I):
            add("shared candidates", rel(path))
        count += 1
        if count > 5000:
            break
        source = read(path)
        for category, pattern in patterns.items():
            hit = pattern.search(source)
            if hit:
                add(category, "%s:%d" % (rel(path), source.count("\n",0,hit.start())+1))
    if count > 5000:
        print("Stopped after 5000 source candidates. Narrow --scope.")
        break
print("Hints only. Check imports, actual versions, rendered behavior and skipped paths.")
for group, hits in groups.items():
    limit = 18 if group in ("design files", "project files", "requested") else 8
    print(f"{group} ({len(hits)}) " + "  ".join(hits[:limit]) + (" …" if len(hits)>limit else ""))
