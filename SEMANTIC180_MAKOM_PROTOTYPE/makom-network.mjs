/**
 * Semantic 180 — Makom prototype.
 * A small deterministic spreading-activation graph.
 * Not a trained neural network; weights are transparent routing parameters.
 */

export const nodes = [
  { id: "MAKOM", label: "מקום", kind: "semantic-root", layer: "lexical", status: "project-node" },
  { id: "PERSON_SPACE", label: "מקומו של אדם", kind: "halachic-concept", layer: "logical-distinction", status: "source-anchor-needed" },
  { id: "FOUR_AMOT_PERSON", label: "ארבע אמות של אדם", kind: "measure-in-context", layer: "source", status: "source-anchored" },
  { id: "FOUR_AMOT_TRANSFER", label: "העברת ארבע אמות ברשות הרבים", kind: "melacha-measure", layer: "source", status: "source-anchored" },
  { id: "RESHUT_HAYACHID", label: "רשות היחיד", kind: "domain", layer: "source", status: "source-anchored" },
  { id: "FOUR_TEFACHIM", label: "ארבעה על ארבעה טפחים", kind: "area-measure", layer: "source", status: "source-anchored" },
  { id: "HAND_AS_PLACE", label: "ידו של אדם חשובה לו כארבעה על ארבעה טפחים", kind: "halachic-place-status", layer: "source", status: "source-anchored" },
  { id: "AKIRAH_HANACHAH", label: "עקירה והנחה", kind: "action-structure", layer: "source", status: "source-anchor-needed" },
  { id: "PERSON_DOMAIN_HYPOTHESIS", label: "ארבע אמות כרשותו של האדם", kind: "interpretive-hypothesis", layer: "interpretation", status: "disputed-or-unsettled" },
  { id: "INDEPENDENT_MEASURE_HYPOTHESIS", label: "ארבע אמות כשיעור עצמאי", kind: "interpretive-hypothesis", layer: "interpretation", status: "disputed-or-unsettled" }
];

export const edges = [
  { from: "MAKOM", to: "PERSON_SPACE", weight: 0.95, relation: "contextualization" },
  { from: "PERSON_SPACE", to: "FOUR_AMOT_PERSON", weight: 0.98, relation: "measure-of-personal-domain" },
  { from: "MAKOM", to: "RESHUT_HAYACHID", weight: 0.82, relation: "halachic-domain" },
  { from: "RESHUT_HAYACHID", to: "FOUR_TEFACHIM", weight: 0.99, relation: "minimum-area-criterion" },
  { from: "MAKOM", to: "HAND_AS_PLACE", weight: 0.94, relation: "hand-counted-as-significant-place" },
  { from: "HAND_AS_PLACE", to: "FOUR_TEFACHIM", weight: 0.98, relation: "legal-equivalence-for-place-status-not-physical-size" },
  { from: "HAND_AS_PLACE", to: "AKIRAH_HANACHAH", weight: 0.88, relation: "place-for-removal-and-placement" },
  { from: "MAKOM", to: "FOUR_AMOT_TRANSFER", weight: 0.88, relation: "transfer-measure" },
  { from: "FOUR_AMOT_TRANSFER", to: "AKIRAH_HANACHAH", weight: 0.62, relation: "melacha-context" },
  { from: "FOUR_AMOT_PERSON", to: "PERSON_DOMAIN_HYPOTHESIS", weight: 0.80, relation: "interpretive-proposal" },
  { from: "FOUR_AMOT_TRANSFER", to: "INDEPENDENT_MEASURE_HYPOTHESIS", weight: 0.55, relation: "interpretive-proposal" }
];

export const sourceAnchors = {
  FOUR_AMOT_PERSON: [
    { source: "שולחן ערוך, אורח חיים, סימן שצ״ו סעיף א׳", claimType: "source-anchor", note: "ד׳ אמות המיוחסות לאדם; יש לאמת את הנוסח וההקשר במהדורת המקור." }
  ],
  FOUR_AMOT_TRANSFER: [
    { source: "רמב״ם, משנה תורה, הלכות שבת, פרק י״ב הלכה ח׳", claimType: "source-anchor", note: "העברת ארבע אמות ברשות הרבים; יש לאמת את הנוסח במהדורת המקור." }
  ],
  RESHUT_HAYACHID: [
    { source: "שולחן ערוך, אורח חיים, סימן שמ״ה סעיף ב׳", claimType: "source-anchor", note: "הגדרת רשות היחיד ותנאי השטח." }
  ],
  HAND_AS_PLACE: [
    { source: "בבלי שבת ה ע״א", claimType: "source-anchor", note: "ידו של אדם חשובה לו כארבעה על ארבעה טפחים; מעמד היד כמקום חשוב לענייני עקירה והנחה." },
    { source: "רמב״ם, משנה תורה, הלכות שבת, פרק י״ג הלכה ב׳", claimType: "source-anchor", note: "פוסק שידו של אדם חשובה לו כארבעה על ארבעה; חפץ בידו נחשב כמונח." }
  ],
  FOUR_TEFACHIM: [
    { source: "שולחן ערוך, אורח חיים, סימן שמ״ה סעיף ב׳", claimType: "source-anchor", note: "שיעור ארבעה טפחים על ארבעה טפחים בהקשר רשות היחיד." }
  ],
  AKIRAH_HANACHAH: [
    { source: "רמב״ם, משנה תורה, הלכות שבת, פרק י״ג הלכה א׳", claimType: "source-anchor", note: "מבנה מלאכת ההוצאה; יש לאמת את פרטי ההקשר." }
  ]
};

/** Four logical processors; software roles, not physical processors. */
export const processors = [
  { id: "P1", name: "Lexical gate", responsibility: "Detect Makom and domain cues" },
  { id: "P2", name: "Logical distinction", responsibility: "Keep measures and legal categories separate" },
  { id: "P3", name: "Source router", responsibility: "Route activated nodes to source anchors" },
  { id: "P4", name: "Verifier", responsibility: "Separate source statements from interpretation and uncertainty" }
];

export function activate(query, { threshold = 0.30, decay = 0.72, maxDepth = 3 } = {}) {
  const q = String(query ?? "");
  const isShabbat = /שבת|הוצאה|רשות|אמות|טפחים|ידו|יד האדם|יד של אדם/.test(q);
  const isPerson = !/ידו|יד האדם|יד של אדם/.test(q) && /אדם|יחיד|מקומו|ארבע אמות/.test(q);
  const isPrivateDomain = /רשות היחיד|מחיצות/.test(q);
  const isTransfer = /מעביר|העברה|רשות הרבים|חוץ לארבע אמות|עקירה|הנחה/.test(q);
  const isHand = /ידו|יד האדם|יד של אדם/.test(q);

  // P1: lexical/domain cue activation.
  const seeds = [{ id: "MAKOM", value: 1 }];
  if (isShabbat && !isHand && /ארבע אמות|ד[׳'] אמות/.test(q)) seeds.push({ id: "FOUR_AMOT_PERSON", value: 0.45 });
  if (isPerson) seeds.push({ id: "PERSON_SPACE", value: 0.8 });
  if (isHand) seeds.push({ id: "HAND_AS_PLACE", value: 0.96 });
  if (isPrivateDomain) seeds.push({ id: "RESHUT_HAYACHID", value: 0.8 });
  if (isTransfer) seeds.push({ id: "FOUR_AMOT_TRANSFER", value: 0.85 });

  const scores = new Map(seeds.map(s => [s.id, s.value]));
  const paths = seeds.map(s => ({ node: s.id, activation: s.value, depth: 0 }));
  let frontier = seeds.map(s => ({ ...s, path: [s.id] }));

  // P2/P3: bounded spreading activation. Maximum activation per node prevents loops.
  for (let depth = 1; depth <= maxDepth; depth++) {
    const next = [];
    for (const active of frontier) {
      for (const edge of edges.filter(e => e.from === active.id)) {
        if (isHand && (edge.to === "FOUR_AMOT_PERSON" || edge.to === "FOUR_AMOT_TRANSFER" || edge.to === "RESHUT_HAYACHID")) continue;
        const value = active.value * edge.weight * decay;
        if (value < threshold || active.path.includes(edge.to)) continue;
        const prior = scores.get(edge.to) ?? 0;
        if (value <= prior) continue;
        scores.set(edge.to, value);
        const path = [...active.path, edge.to];
        next.push({ id: edge.to, value, path });
        paths.push({ node: edge.to, activation: Number(value.toFixed(4)), depth, via: edge.relation, path });
      }
    }
    frontier = next;
    if (!frontier.length) break;
  }

  // P4: activated nodes are annotated with source/interpretation status.
  const ranked = [...scores.entries()]
    .sort((a, b) => b[1] - a[1])
    .map(([id, activation]) => {
      const node = nodes.find(n => n.id === id);
      return {
        ...node,
        activation: Number(activation.toFixed(4)),
        sources: sourceAnchors[id] ?? [],
        epistemicClass: node.status === "source-anchored" ? "source-anchor-needs-text-verification"
          : node.kind === "interpretive-hypothesis" ? "interpretation"
          : node.status
      };
    });

  return {
    query: q,
    unitWarning: isHand && /אמות/.test(q) && !/טפחים/.test(q)
      ? "נמצא אי-דיוק ביחידה: מקור הדין אומר ארבעה על ארבעה טפחים, לא אמות. אין להמיר את היחידות; יש לנתב לפי דין היד כמקום חשוב."
      : null,
    processors,
    activated: ranked,
    paths,
    guardrails: [
      "Do not conflate amot with tefachim.",
      "The hand is treated as a significant 4x4 tefachim place for relevant Shabbat transfer rules; this is legal status, not a claim about its physical dimensions.",
      "Do not equate a person's four cubits with reshut hayachid without a sourced argument.",
      "Treat the domain-as-personal-property account and the independent-measure account as interpretations until the source analysis resolves their status.",
      "Source anchors are not quotations; verify exact text and edition before quoting."
    ]
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const query = process.argv.slice(2).join(" ") || "האם ארבע אמות הן מקומו של היחיד לעניין הוצאה בשבת?";
  console.log(JSON.stringify(activate(query), null, 2));
}
