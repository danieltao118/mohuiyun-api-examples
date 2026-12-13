#!/usr/bin/env node
/**
 * Zero-dependency Node.js (>= 20) example for Mohuiyun API (https://api.whenitreset.com/v1).
 *
 * Usage:
 *   export MOHUIYUN_API_KEY="<YOUR_MOHUIYUN_API_KEY>"
 *   node examples/node-openai-sdk.mjs
 */

const baseUrl = (process.env.MOHUIYUN_BASE_URL || "https://api.whenitreset.com/v1").replace(/\/+$/, "");
const apiKey = (process.env.MOHUIYUN_API_KEY || "").trim();
const model = process.env.MOHUIYUN_MODEL || "glm-5.3-flash";

if (!apiKey) {
  console.error("Set MOHUIYUN_API_KEY before running (create key at https://console.whenitreset.com).");
  process.exit(1);
}

const response = await fetch(`${baseUrl}/chat/completions`, {
  method: "POST",
  headers: {
    "Authorization": `Bearer ${apiKey}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    model,
    messages: [
      { role: "user", content: "Reply with OK and the model role in one short sentence." },
    ],
    max_tokens: 64,
  }),
});

if (!response.ok) {
  const errText = await response.text();
  console.error(`HTTP ${response.status}: ${errText}`);
  process.exit(1);
}

const data = await response.json();
console.log(data.choices?.[0]?.message?.content ?? JSON.stringify(data, null, 2));
