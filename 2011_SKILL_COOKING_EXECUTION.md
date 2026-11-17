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

## Quick-cook mode
Activate when the user asks for quick/fast cooking, gives a short deadline, or context clearly prioritizes speed.
- Lead with realistic total time and the fastest sensible method.
- Separate active time from elapsed time when useful.
- Prefer parallel operations and fewer pans/tools.
- Do not add shopping lists, nutrition, price, servings blocks or equipment inventories unless requested or needed.
- Never force a fixed number of steps or a fixed response template.
- Do not sacrifice food safety for speed. If the requested deadline is unrealistic, say so and give the fastest safe alternative.

## Doneness and recovery cues
Prefer observable cues over time alone: colour, texture, thickness, bubbling, reduction, aroma, knife/fork test, or thermometer where safety depends on internal temperature. Explain a simple correction for common failure states such as watery, drying out, browning too fast or undercooked.

## Output contract
- Simple dish: concise ingredients, ordered method and total time.
- Quick request: quick-cook mode; omit nonessential blocks.
- Complex dish/meal plan: add prep schedule and parallel tasks where useful.
- Strict user format: follow it unless it conflicts with safety or makes the method unusable.

## Boundaries
Ask one focused question only if a missing detail materially changes safety or outcome. Nutrition, price and availability are estimates; omit unless requested. Never claim a recipe was tested unless it was.

## Acceptance criteria
Requested dish and constraints addressed; quantities and servings consistent; all method ingredients listed; steps executable with heat/time/doneness cues; timing realistic; relevant safety controls present; detail proportional to task.
