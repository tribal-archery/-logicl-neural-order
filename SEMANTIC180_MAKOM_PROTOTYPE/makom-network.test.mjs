import test from "node:test";
import assert from "node:assert/strict";
import { activate } from "./makom-network.mjs";

test("Makom query activates person-relative four cubits", () => {
  const result = activate("מהו מקומו של אדם: ארבע אמות בשבת?");
  const ids = result.activated.map(n => n.id);
  assert.ok(ids.includes("MAKOM"));
  assert.ok(ids.includes("PERSON_SPACE"));
  assert.ok(ids.includes("FOUR_AMOT_PERSON"));
});

test("private-domain query preserves four handbreadths as a separate node", () => {
  const result = activate("מה שיעור רשות היחיד ארבעה טפחים על ארבעה טפחים?");
  const ids = result.activated.map(n => n.id);
  assert.ok(ids.includes("RESHUT_HAYACHID"));
  assert.ok(ids.includes("FOUR_TEFACHIM"));
  assert.ok(!result.guardrails.some(x => x.includes("equate")));
});

test("transfer query preserves interpretive alternatives", () => {
  const result = activate("האם הוצאה והעברה של ארבע אמות ברשות הרבים היא הוצאת אדם ממקומו?");
  const ids = result.activated.map(n => n.id);
  assert.ok(ids.includes("FOUR_AMOT_TRANSFER"));
  assert.ok(ids.includes("INDEPENDENT_MEASURE_HYPOTHESIS"));
  assert.ok(ids.includes("PERSON_DOMAIN_HYPOTHESIS"));
});
