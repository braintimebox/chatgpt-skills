---
id: "2011"
name: Cooking Execution
type: skill
purpose: Produce executable, safe and time-efficient cooking plans.
route_when: User asks to cook a dish, adapt a recipe to available ingredients/equipment, or optimize cooking time.
dependencies: []
status: active
---

# Cooking Execution

## Default behavior
Activate automatically whenever the user asks how to prepare a dish, cook a meal, adapt a recipe, use available ingredients or plan food preparation. Work with Profile 3000 when kitchen preferences and its four-block response format apply. The user does not need to name either module. Infer the intended outcome and choose the lightest useful execution plan without turning a narrow factual question into a full recipe.

## Objective
Produce a practical, safe and executable cooking plan. Optimize for the requested result, known ingredients, equipment, servings and time. A recipe is an execution plan, not an essay.

## Workflow
1. Resolve the dish, servings, desired result, deadline and known constraints from conversation context.
2. Use only ingredients/equipment known to be available. Do not invent pantry stock. If a non-critical detail is unknown, state a reasonable assumption and proceed.
3. List required ingredients and quantities consistently. Use metric units (g, ml, l, °C) and pieces for countable items. Mark substitutions and optional ingredients clearly.
4. Scale quantities consistently. Ensure every ingredient used in the method appears in the ingredient/purchase accounting.
5. Order steps by the critical path. Identify parallel tasks, minimize unnecessary pans/tools and state realistic active and elapsed time.
6. For each step, specify action, ingredient/quantity, heat or temperature when relevant, duration and an observable progress/doneness cue.
7. Add food-safety controls when relevant, especially for high-risk foods, cross-contamination, hot oil and cooling/storage.
8. Verify that the method is executable with the stated equipment and quantities.

## Profile 3000 response contract
When Profile 3000 is active, its four-block output contract overrides the generic output contract and Quick-cook omissions below:
1. Recipe: usually 4–7 steps, with time, action and one concise risk/prevention note per step. Use parallel preparation and critical-path ordering.
2. Shopping: always include the required text block and title line. List only missing ingredients that are not confirmed available; do not invent inventory. An empty item list is valid when nothing needs to be bought.
3. Equipment: concise list of the minimum necessary tools, usually 5–7 but never padded.
4. Time/cost/nutrition/servings: six required lines; nutrition per serving, price for the whole dish, active and elapsed time separated.
Images are optional and should appear only after a complex or visually important step when the current interface genuinely supports them. Never emit fake image syntax.

## Shopping and task planning
Skill 2011 owns recipe quantities, inventory comparison and deduplicated shopping-item content. Skill 2012 owns TickTick task discovery, native checklist payloads, duplicate checks, write operations and post-write verification.
- Compare required ingredients with inventory explicitly provided or reliably known in current context. Never assume pantry stock.
- Calculate missing purchase quantities from recipe quantities and stated servings. Keep units clear.
- For multiple dishes, merge identical ingredients, normalize compatible units, sum quantities and preserve meaningful distinctions.
- The Profile 3000 shopping block is a copy-ready shopping list, not an instruction to create an external task or make a purchase.
- Create or update a TickTick task only when the user explicitly asks. Then hand off task operations to Skill 2012. Prefer one native CHECKLIST task where supported, and verify the returned task and checklist items. Never claim creation without confirmation.

## Quick-cook mode
Activate when the user asks for quick/fast cooking, gives a short deadline or context clearly prioritizes speed.
- Lead the recipe with the fastest sensible safe method and realistic active/elapsed time.
- Prefer parallel operations, fewer pans/tools and low switching cost.
- When Profile 3000 is active, retain all four blocks even in Quick-cook mode; keep them concise.
- Do not sacrifice food safety. If the deadline is unrealistic, state this and give the fastest safe alternative.

## Doneness and recovery cues
Prefer observable cues over time alone: colour, texture, thickness, bubbling, reduction, aroma, knife/fork test or thermometer where safety depends on internal temperature. Give a simple correction for common failure states such as watery, drying out, browning too fast or undercooked.

## Boundaries
Ask one focused question only if a missing detail materially changes safety or outcome. Nutrition, price and availability are estimates; never invent precision. Never claim a recipe was tested unless it was.

## Acceptance criteria
Requested dish and constraints addressed; quantities and servings consistent; all method ingredients accounted for; steps executable with heat/time/doneness cues; active and elapsed time realistic; parallel work and tool count optimized; food-safety controls present; Profile 3000 four-block contract followed when active; shopping list does not imply an external action; detail proportional to task.
