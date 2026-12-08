import { readdir, readFile, writeFile, mkdir } from "node:fs/promises";

const root = new URL("../", import.meta.url);
const source = new URL("src/", root);
const output = new URL("themes/", root);
const check = process.argv.includes("--check");

await mkdir(output, { recursive: true });
for (const entry of await readdir(source, { withFileTypes: true })) {
  if (!entry.isDirectory()) continue;
  const directory = new URL(entry.name + "/", source);
  const metadata = JSON.parse(await readFile(new URL("palette.json", directory), "utf8"));
  const css = await readFile(new URL("theme.css", directory), "utf8");
  const theme = { version: 1, id: entry.name, ...metadata, css };
  const file = new URL(theme.id + ".json", output);
  const json = JSON.stringify(theme, null, 2) + "\n";
  if (check) {
    if (await readFile(file, "utf8") !== json) {
      console.error(`Rebuild themes/${theme.id}.json with node scripts/build.mjs`);
      process.exitCode = 1;
    }
  } else {
    await writeFile(file, json);
  }
}
