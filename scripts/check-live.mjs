// Reports whether each live address in data/projects.json answers. Never fails the run.
//   node scripts/check-live.mjs
import { readFileSync } from "node:fs";

const { projects } = JSON.parse(readFileSync(new URL("../data/projects.json", import.meta.url), "utf8"));
for (const p of projects.filter((x) => x.live)) {
  let result = "no answer";
  for (let attempt = 0; attempt < 2; attempt += 1) {
    try {
      const res = await fetch(p.live, { signal: AbortSignal.timeout(20000) });
      result = `${res.status} ${res.url}`;
      if (res.ok) break;
    } catch (err) {
      result = `error ${err.cause?.code || err.name}`;
    }
  }
  console.log(`LIVECHECK\t${p.rank}\t${p.live}\t${result}`);
}
