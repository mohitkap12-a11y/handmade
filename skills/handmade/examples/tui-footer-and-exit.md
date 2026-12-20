# TUI — key hints and safe exit (Go + Bubble Tea)

## ❌ Bad
```go
func main() {
    p := tea.NewProgram(model{})
    p.Run()            // error ignored; no alt screen; no hints in the UI
}
// View(): renders a list with no indication of available keys; 'x' deletes instantly.
```
**Problems:** users don't know the keys, `x` destroys without confirmation, a panic leaves the terminal in raw mode, and errors are swallowed.

## ✅ Good
```go
func main() {
    p := tea.NewProgram(newModel(), tea.WithAltScreen())
    if _, err := p.Run(); err != nil {          // Bubble Tea restores the terminal on exit/panic
        fmt.Fprintln(os.Stderr, "error:", err)
        os.Exit(1)
    }
}

func (m model) View() string {
    if m.width < 60 || m.height < 12 {
        return "Terminal too small — need at least 60×12"
    }
    body := m.list.View()
    status := m.status            // e.g. "Deleted 'invoice.pdf' · u to undo" (auto-clears after 5s)
    if m.confirming {
        status = fmt.Sprintf("Delete %q? y/N", m.list.SelectedItem().Title())
    }
    help := dim("↑↓/jk move · enter copy · / filter · d delete · u undo · ? help · q quit")
    return lipgloss.JoinVertical(lipgloss.Left, body, status, help)
}
```
**Why it's better:** it uses the alternate screen and exits cleanly with a real exit code, shows context-specific key hints, handles a minimum size, asks for inline confirmation that defaults to No, and supports undo for recent deletes. The status line gives honest feedback.
