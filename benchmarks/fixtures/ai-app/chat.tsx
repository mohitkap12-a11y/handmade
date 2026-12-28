import { Sparkles } from "lucide-react";
const lines = ["Thinking…", "Consulting the oracle…", "Almost there…"]; // seed: AG1
export function Ask({ busy, step }: { busy: boolean; step: number }) {
  return (
    <div>
      <button disabled={busy}><Sparkles /> Ask</button> {/* seed: C15 */}
      <p>{lines[step % lines.length]}</p>
    </div>
  );
}
