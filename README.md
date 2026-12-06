# TerminalFM

A keyboard-driven, dual-pane terminal file manager written in Go. It takes inspiration from modern terminal interfaces such as Superfile while keeping the workflow focused and cross-platform on Linux and Windows.

## Features

- Dual directory panes with independent navigation and active-pane highlighting.
- File and folder preview with metadata and a short text preview.
- Search/filter the current directory.
- Create files and folders, rename items, and confirm before deleting.
- Copy or move files and folders to the other pane.
- Directories sort before files; hidden entries are visible.
- Responsive terminal layout and keyboard shortcuts.

## Requirements

Go 1.26 or newer.

## Run

```sh
go run .
```

Build for Linux:

```sh
GOOS=linux GOARCH=amd64 go build -o terminalfm .
```

Build for Windows:

```powershell
go build -o terminalfm.exe .
```

From Linux, cross-compile for Windows with:

```sh
GOOS=windows GOARCH=amd64 go build -o terminalfm.exe .
```

## Keyboard shortcuts

| Key | Action |
|---|---|
| `↑` / `↓` or `j` / `k` | Move selection |
| `Enter` / `→` | Open folder or preview a file |
| `←` / `Backspace` | Go to parent folder |
| `Tab` | Switch between panes |
| `c` / `m` | Copy / move selection to the other pane |
| `n` / `N` | Create a file / folder |
| `r` / `F2` | Rename selection |
| `d` | Delete selection after confirmation |
| `/` | Filter the current directory |
| `Esc` | Cancel or clear the filter |
| `?` / `F1` | Show shortcuts |
| `q` / `Ctrl+C` | Quit |

Copy and move operations stop if the destination already exists. File previews load in the background and are limited to small regular text files (up to 1 MiB); binary files and special files are identified without rendering their contents.
# G-Ox
