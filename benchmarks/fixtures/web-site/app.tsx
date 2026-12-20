import { useState } from "react";

export function DeleteButton({ id }: { id: string }) {
  return (
    <button onClick={async () => { await fetch(`/api/items/${id}`, { method: "DELETE" }); }}> {/* seed: C4 */}
      Delete
    </button>
  );
}

export function load() {
  fetch("/api/items").then(r => r.json()).catch(() => {}); // seed: C3
}

export function confirmDelete() {
  if (confirm("Are you sure?")) { remove(); } // seed: C1
}

export function Otp() {
  return <input aria-label="Code" onPaste={(e) => e.preventDefault()} />; // seed: W5
}

export function when(d: Date, n: number) {
  const label = n === 1 ? "file" : "files"; // seed: F5
  return d.toLocaleDateString('en-US') + " " + label; // seed: F5
}
