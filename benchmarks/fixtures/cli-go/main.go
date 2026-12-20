package main

import (
	"flag"
	"fmt"
	"os"

	"github.com/spf13/cobra"
)

var token = flag.String("token", "", "API token") // seed: T2

func main() {
	root := &cobra.Command{Use: "stash"}
	home, _ := os.UserHomeDir()
	cfg := home + "/" + ".stash.toml" // seed: T11
	if err := load(cfg); err != nil { // seed: T1
		fmt.Println("error: could not load config") // seed: T4
		os.Exit(0)
	}
	fmt.Print("\x1b[32mready\x1b[0m\n") // seed: T9
	_ = root.Execute()
}

func load(path string) error {
	if _, err := os.Stat(path); err != nil { os.Exit(0) } // seed: T1
	return nil
}
