# Find post ideas

Use [content strategy](content-strategy.md) if the audience or purpose needs work. Start with a real source, a recurring question or a subject the user knows well. If the brief is thin, offer candidate angles as possibilities. Ask for a detail only when the answer would otherwise depend on making up a fact.

## Optional Hypefury evidence

Only read account data relevant to the request. Resolve the workspace through [onboarding](onboarding.md) first and verify returned workspace IDs.

- For ideas based on past results, use `get-post-analytics` for a supported account (X, Threads, LinkedIn or Instagram). Select the relevant platform and UTC date range. Explain which metric and sample informed the choice. Compare similar posts on the same account, consider post age, and keep missing values unknown. These are stored lifetime results for posts in that date range. Treat patterns as hypotheses. Use `nextOffset` if more results are necessary.
- For ideas based on Sonar, use `get-social-listening-mentions`. Group actual questions or objections by theme. Multiple keyword matches can describe the same post. Respect truncated text, omit personal details and leave review statuses alone. Use `next_cursor` with the same filters if needed.
- If evidence is missing, say what was unavailable. Offer ideas based on the brief separately. Never imply that hypothetical ideas came from a customer, a trend or account performance.

## Generate and select

Try several angles on the same material. What decision was hard? What surprised someone? What can the reader try? What is still unknown? What assumption could they test? Match the requested count and range. When two ideas would teach the same thing, combine them or change the takeaway.

For example, a library got repeated questions about which donated tomato seeds grow in pots. It added a space for growing conditions on the donation envelope. Three different ideas follow.

| Angle | Reader takeaway |
| --- | --- |
| A gardener staring at a packet marked only “tomato” | What to ask before choosing seeds for a balcony |
| A volunteer redesigning the packet | How to turn a recurring question into a better label |
| A librarian planning the next swap | How to check whether the new field actually helps |

Offer each idea with a concrete opening or premise and a short payoff. If choosing a favorite, explain the fit with the goal and available evidence. Avoid invented engagement scores. For an ideas-only request, stop before drafting.
