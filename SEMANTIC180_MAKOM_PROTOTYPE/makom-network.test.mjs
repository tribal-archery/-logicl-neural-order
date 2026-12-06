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
});

test("hand is routed as a legally significant 4x4 tefachim place", () => {
  const result = activate("ידו של אדם חשובה כד׳ אמות על ד׳ אמות לעניין הוצאה בשבת");
  const ids = result.activated.map(n => n.id);
  assert.ok(ids.includes("MAKOM"));
  assert.ok(ids.includes("HAND_AS_PLACE"));
  assert.ok(ids.includes("FOUR_TEFACHIM"));
  assert.ok(ids.includes("AKIRAH_HANACHAH"));
  const hand = result.activated.find(n => n.id === "HAND_AS_PLACE");
  assert.ok(hand.sources.some(s => s.source.includes("שבת ה")));
  assert.ok(hand.sources.some(s => s.source.includes("פרק י״ג הלכה ב׳")));
  assert.match(result.unitWarning, /טפחים, לא אמות/);
});

test("hand rule does not create a false four-amot equivalence", () => {
  const result = activate("ידו של אדם חשובה כארבעה על ארבעה טפחים בשבת");
  const hand = result.activated.find(n => n.id === "HAND_AS_PLACE");
  assert.ok(hand);
  assert.equal(hand.label.includes("טפחים"), true);
  assert.equal(hand.label.includes("אמות"), false);
});
