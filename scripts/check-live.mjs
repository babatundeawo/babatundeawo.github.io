// Reports whether each live address in data/projects.json answers. Never fails the run.
//   node scripts/check-live.mjs
import { readFileSync } from "node:fs";

const { projects } = JSON.parse(readFileSync(new URL("../data/projects.json", import.meta.url), "utf8"));
async function check(p) {
  let result = "no answer";
  for (let attempt = 0; attempt < 2; attempt += 1) {
    try {
      const res = await fetch(p.live, { signal: AbortSignal.timeout(20000) });
      result = `${res.status} ${res.url}`;
      await res.body?.cancel().catch(() => {}); // the status is already known
      if (res.ok) break;
    } catch (err) {
      result = `error ${err.cause?.code || err.name}`;
    }
  }
  return `LIVECHECK\t${p.rank}\t${p.live}\t${result}`;
}

// Ten at a time, so that even a stalled network finishes within a few minutes.
const live = projects.filter((x) => x.live);
for (let i = 0; i < live.length; i += 10) {
  for (const line of await Promise.all(live.slice(i, i + 10).map(check))) console.log(line);
}
