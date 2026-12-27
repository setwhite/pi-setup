---
name: design
description: Design a new system or find a simpler alternative to an existing one.
---

Sketch a design from the required behavior and external constraints.
Use the current implementation as a baseline, not a specification.

Try to remove the most expensive step before optimizing it.
Check whether another component already has the data or can make the decision.
If every proposal depends on the same assumption, try a design without it.

If a prototype is cheap, use it to test the riskiest assumption on a real task.
Use failures to revise the design or try a different approach.

Trace a likely requirement change through each design.
Compare migration costs, ongoing maintenance, and extra work for callers, users, and operators.
Ignore sunk costs.

Explain which trade-off drives your recommendation and what evidence would change it.
