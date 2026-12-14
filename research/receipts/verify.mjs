// Independent iterative verifier. No paths or instructions are taken from the manifest.
import {createHash} from "node:crypto";
import {openSync, fstatSync, lstatSync, readSync, closeSync} from "node:fs";

function requireTrue(ok, message) {
  if (!ok) throw new Error(message);
}

function bytes(path, budget) {
  const s = lstatSync(path);
  requireTrue(s.isFile() && s.size <= budget, "Expected regular file within budget");
  const fd = openSync(path, "r");
  try {
    const f = fstatSync(fd);
    requireTrue(f.dev === s.dev && f.ino === s.ino, "Input replaced");
    let used = 0;
    const buf = Buffer.alloc(s.size + 1);
    while (used < buf.length) {
      const n = readSync(fd, buf, used, buf.length - used, null);
      if (!n) break;
      used += n;
    }
    requireTrue(used === s.size, "Input size changed");
    return buf.subarray(0, used);
  } finally {
    closeSync(fd);
  }
}

function hash(...chunks) {
  const h = createHash("sha256");
  for (const chunk of chunks) h.update(chunk);
  return h.digest();
}

function check([manifest, ...args]) {
  const paths = new Map();
  const flags = new Map();
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === "--root" || arg === "--previous") {
      const value = args[++i];
      requireTrue(!flags.has(arg) && /^[a-f0-9]{64}$/.test(value), "Invalid digest");
      flags.set(arg, value);
    } else {
      const eq = arg.indexOf("=");
      const label = arg.slice(0, eq);
      requireTrue(eq > 0 && eq < arg.length - 1 && !paths.has(label) &&
                  /^[a-z0-9][a-z0-9._-]{0,63}$/.test(label), "Bad or repeated binding");
      paths.set(label, arg.slice(eq+1));
    }
  }
  requireTrue(manifest && paths.size && paths.size <= 128 && flags.has("--root"),
              "Expected MANIFEST --root HEX [--previous HEX] LABEL=PATH ...");
  const original = bytes(manifest, 65536);
  const files = [];
  let nodes = [];
  let left = 64 * 1024 * 1024;
  for (const label of Array.from(paths.keys()).sort()) {
    const content = bytes(paths.get(label), left);
    left -= content.length;
    const digest = hash(content);
    files.push({bytes: content.length, label, sha256: digest.toString("hex")});
    const size = Buffer.alloc(8);
    size.writeBigUInt64BE(BigInt(content.length));
    nodes.push(hash(Buffer.from([0,label.length]), label, size, digest));
  }
  while (nodes.length > 1) {
    const next = [];
    for (let i = 0; i < nodes.length; i += 2) {
      next.push(i+1 < nodes.length ?
        hash(Buffer.from([1]),nodes[i],nodes[i+1]) : nodes[i]);
    }
    nodes = next;
  }
  const previous = flags.get("--previous") ?? null;
  const version = "atlas-receipt-v1";
  const tree = nodes[0].toString("hex");
  const link = previous ? Buffer.from("01" + previous,"hex") : Buffer.from([0]);
  const root = hash(Buffer.from([2]), version, Buffer.from([0, files.length]),
                    link, nodes[0]).toString("hex");
  const expected = Buffer.from(JSON.stringify({files,previous,root,tree,version}) + "\n");
  requireTrue(root === flags.get("--root") && original.equals(expected),
              "Receipt, external root or supplied files disagree");
  console.log(root);
}

try {
  check(process.argv.slice(2));
} catch (error) {
  console.error(error.message);
  process.exitCode = 2;
}
