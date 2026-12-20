import { useState } from "react";

export function SaveButton({ onSave }: { onSave: () => Promise<void> }) {
  const [pending, setPending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  return (
    <>
      <button
        disabled={pending}
        aria-busy={pending}
        onClick={async () => {
          setPending(true);
          setError(null);
          try { await onSave(); } catch (e) { setError("Couldn't save. Check your connection and try again."); }
          finally { setPending(false); }
        }}
      >
        {pending ? "Saving…" : "Save"}
      </button>
      {error && <p role="alert">{error}</p>}
      <label htmlFor="name">Name</label>
      <input id="name" autoComplete="name" />
      <img src="/shot.avif" alt="Settings window" width={1200} height={800} />
    </>
  );
}
