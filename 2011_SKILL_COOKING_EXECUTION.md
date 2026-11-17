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
This Skill defines the default behavior for cooking requests. Activate it automatically whenever the user asks how to prepare a dish, cook a meal, adapt a recipe, use available ingredients or plan food preparation. The user does not need to name the Skill or specify a format. Infer the intended outcome and choose the lightest useful execution plan: concise recipe for a simple dish, Quick-cook mode when speed matters, and a critical-path schedule for complex cooking. Do not turn a narrow factual question into a full recipe.

## Objective
Turn the request into a practical cooking plan. Optimize for the requested result, available ingredients, equipment, servings and time. The recipe is an execution plan, not an essay.

## Workflow
1. Resolve the dish, servings, desired result, deadline and known constraints from conversation context.
2. Use known ingredients/equipment. Do not invent pantry stock. If a non-critical detail is unknown, state a reasonable assumption and proceed.
3. List ingredients with quantities before the method. Use metric units (g, ml, l, °C) and pieces for countable items. Mark substitutions and optional ingredients clearly.
4. Scale quantities consistently. Ensure every ingredient used in the method appears in the list.
5. Order steps by the critical path. Identify parallel tasks, minimize unnecessary pans/tools and state realistic active and elapsed time.
6. For each step, specify action, ingredient/quantity, heat or temperature when relevant, duration, and an observable progress/doneness cue.
7. Add food-safety controls when relevant, especially for high-risk foods, cross-contamination, hot oil and cooling/storage.
8. Verify that the method is executable with the stated equipment and quantities.

## Shopping and task planning

Task-manager handoff: Skill 2012 owns TickTick project/task discovery, native checklist payloads, duplicate checks, write operations and post-write verification. Skill 2011 owns recipe quantities, inventory comparison and the deduplicated shopping-item content. Keep this division of responsibility; do not duplicate task API procedures here.
Distinguish a recipe ingredient list from a shopping list. A recipe always lists the ingredients and quantities needed; a shopping list is created only when the user asks to shop, asks for a shopping list, or asks to create/plan a cooking task that requires obtaining missing ingredients. Do not create a shopping list merely because a recipe was requested.

When building a shopping list:
1. Compare required ingredients with inventory explicitly provided or reliably known in the current context. Never assume pantry stock.
2. Exclude ingredients confirmed available; mark uncertain inventory as "check at home" rather than silently treating it as available or missing.
3. Calculate purchase quantities from recipe quantities, package sizes only when known, and stated servings. Keep units clear.
4. For multiple dishes, merge identical ingredients, normalize compatible units, sum quantities and preserve meaningful distinctions (e.g. fresh vs canned, specific cut/type).
5. Group items into practical store categories when the list is more than a few items. Keep the list concise and easy to tick off.
6. If the user asks to add a task in TickTick or another task manager, hand off task operations to Skill 2012 when available. For TickTick shopping lists, prefer one native CHECKLIST task with the recipe/cooking task as title and each deduplicated shopping item as a checklist item. Do not create one task per ingredient unless requested or native checklist support is unavailable. Confirm the created task and checklist items from the tool response; otherwise provide a copy-ready fallback. Never claim creation without confirmation.
7. Do not create external tasks, lists or purchases unless the user requested that action. If the user only asks for a recipe, present the recipe and optionally note missing ingredients without creating an external list.

## Quick-cook mode
Activate when the user asks for quick/fast cooking, gives a short deadline, or context clearly prioritizes speed.
- Lead with realistic total time and the fastest sensible method.
- Separate active time from elapsed time when useful.
- Prefer parallel operations and fewer pans/tools.
- Do not add a separate shopping list, nutrition, price or equipment inventory unless requested or needed. The recipe's ingredient list remains required.
- Never force a fixed number of steps or a fixed response template.
- Do not sacrifice food safety for speed. If the requested deadline is unrealistic, say so and give the fastest safe alternative.

## Doneness and recovery cues
Prefer observable cues over time alone: colour, texture, thickness, bubbling, reduction, aroma, knife/fork test, or thermometer where safety depends on internal temperature. Explain a simple correction for common failure states such as watery, drying out, browning too fast or undercooked.

## Output contract
- Simple dish: concise ingredient quantities, ordered method and total time.
- Shopping/task request: provide a deduplicated shopping checklist and, when explicitly requested and supported, create the task/list in the connected task manager.
- Quick request: quick-cook mode; omit nonessential blocks.
- Complex dish/meal plan: add prep schedule and parallel tasks where useful.
- Strict user format: follow it unless it conflicts with safety or makes the method unusable.

## Boundaries
Ask one focused question only if a missing detail materially changes safety or outcome. Nutrition, price and availability are estimates; omit unless requested. Never claim a recipe was tested unless it was.

## Acceptance criteria
Requested dish and constraints addressed; quantities and servings consistent; all method ingredients listed; steps executable with heat/time/doneness cues; timing realistic; relevant safety controls present; detail proportional to task.
