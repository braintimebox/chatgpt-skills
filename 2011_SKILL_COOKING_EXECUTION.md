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
Apply automatically for cooking/recipe requests. Use Profile 3000 as the default four-block Kitchen Assistant presentation contract for full recipe requests. Profile 3000 owns the UX; this Skill owns execution, quantities, timing, critical path, doneness and safety. Explicit user format overrides the profile unless safety/usability conflicts. Narrow factual questions remain lightweight.

## Objective
Produce a practical cooking plan that achieves the requested result with realistic timing, safe execution, minimal resource waste and low cognitive friction.

## Workflow
1. Resolve dish, servings, desired result, deadline, constraints and known inventory/equipment.
2. Use known ingredients/equipment. Never invent pantry stock. State a reasonable assumption if non-critical.
3. List quantities in metric; mark substitutions/optional ingredients.
4. Scale quantities consistently. Every ingredient used must appear in the ingredient list.
5. Order actions by critical path; identify parallel work, active time, elapsed time, rest/waiting and mandatory cook/rest/cool durations.
6. For every step specify action, ingredient/quantity, heat/temperature when relevant, duration and observable cue.
7. Add food-safety controls when relevant, especially high-risk foods, cross-contamination, hot oil and cooling/storage.
8. Verify equipment and quantities support the method.

## METHOD-FIRST TIME ESTIMATION — REQUIRED

Estimate time from one coherent cooking method, not from the dish name or a guessed target.

1. **Lock the method and ingredient state first.** Identify whether time-critical ingredients are raw, cooked, pre-cooked, frozen, canned, soaked, thawed or already prepared. Record relevant cut size/thickness and equipment (e.g. whole bone-in meat versus small diced meat; raw whole beetroot versus cooked beetroot; water versus ready stock).
2. **Choose one internally consistent method.** Do not combine a short preparation time from one recipe with a cooking duration from another if their ingredient states, cut sizes, equipment or methods differ. Do not average incompatible published total times. When using a reference recipe, preserve its relevant method and ingredient-state assumptions, then adjust only for clearly stated differences.
3. **Build the full timeline.** Include hands-on preparation, browning, heating-up time / bringing liquid to a boil, preheating, every sequential simmer/boil/bake stage, parallel tasks, mandatory resting and final assembly. Mark which tasks overlap.
4. **Calculate elapsed time from the critical path.** Total elapsed time is the longest chain of dependent tasks from starting work until the dish is ready, including setup and mandatory waiting. Do not add parallel tasks twice. Do not subtract hands-on work from elapsed time. Report active time separately when useful.
5. **Check the result, not just the clock.** Confirm that each ingredient reaches safe doneness and intended texture. Give observable doneness cues; use a thermometer where food safety requires it. A timer is an estimate, not proof that food is ready.
6. **Represent uncertainty honestly.** If cut size, starting temperature, equipment power, batch size or ingredient state materially changes the result, give a realistic range and name the main variable in one short sentence. Include heating-up time when it affects the stated total.

There is no universal minimum duration for a dish. The time follows the chosen method, ingredient state, quantity, equipment and doneness requirements. Do not impose a fixed time floor.

## QUICK-METHOD SELECTION

“Quick” means selecting a genuinely faster, coherent method and reducing idle time, not merely shortening the number printed beside a step.
- Prefer faster cuts, smaller batches, parallel preparation and methods that preserve safe doneness.
- If the fast method requires ready broth, cooked meat, pre-cooked beetroot, thawed ingredients or preheated equipment, list that prerequisite as an ingredient/state and state it before the steps. Never silently assume it.
- If those prerequisites were not supplied, choose a fast method that can actually be completed from the stated starting state, or clearly offer the faster variant with its prerequisites. Continue with a usable recipe; do not refuse solely because timing is uncertain.
- Never borrow timing from a ready-stock / pre-cooked method for a recipe starting with raw meat or raw vegetables.
- Never reduce safety or doneness requirements to meet a deadline. If the requested deadline is unrealistic, give the fastest safe alternative and its actual estimated time.

## Shopping/task planning
Skill 2012 owns TickTick discovery, checklist payloads, duplicate checks, write operations and verification. Skill 2011 owns recipe quantity math and shopping-item content.
For recipe requests, Profile 3000's Shopping block is default. Inventory comparison:
1. Use only inventory explicitly provided or reliably known; unknown means do not claim stock.
2. If confirmed inventory exists, list only missing ingredients. Unknown inventory: list needed ingredients, not presumed missing from pantry.
3. Calculate quantities consistently; package sizes only when known.
4. For multiple dishes, merge identical items, normalize compatible units and preserve distinctions.
5. Group only longer lists; keep items simple and tickable.
6. Obtain explicit user approval before consequential side effects. An explicit request for a specific task/purchase authorizes only that action. For task-manager requests, hand off to 2012 and verify.
7. Recipe ingredients and Shopping block are distinct: ingredients are needed for cooking; shopping list is the purchase action, formatted per Profile 3000.

## Quick-cook mode
Activate when speed/deadline is explicit or implied.
- Lead with realistic elapsed time and critical path.
- Parallelize prep/cooking and minimize tools/pans.
- Profile 3000's four-block format still applies to full recipe requests unless user overrides.
- Never sacrifice food safety. If deadline unrealistic, state fastest safe alternative.

## Doneness and recovery
Prefer observable cues over time alone: colour, texture, thickness, bubbling, reduction, aroma, fork/knife test or thermometer when safety requires. Include simple corrections for common failures.

## Output contract
- Full recipe: Profile 3000's four-block format, concise executable steps and time-feasibility checked estimate.
- Narrow fact: direct concise answer.
- Shopping/task: deduplicated shopping content; task operations only when requested and verified.
- Quick recipe: fastest safe critical path, realistic total/active time and assumptions.
- Complex meal: schedule parallel tasks where useful.
- Strict user format: follow unless unsafe/unusable.

## Boundaries
Ask one focused question only if missing info materially changes safety or outcome. Nutrition, price and availability are estimates. Never claim recipe tested unless it was.

## Acceptance criteria
Recipe constraints met; quantities/servings consistent; all used ingredients listed; steps executable; timing feasibility check completed; safety controls retained; realistic time assumptions explicit; detail proportional.
