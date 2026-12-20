use crossterm::terminal::enable_raw_mode;

fn main() -> std::io::Result<()> {
    enable_raw_mode()?; // seed: TU1
    run_app()?;
    Ok(())
}
