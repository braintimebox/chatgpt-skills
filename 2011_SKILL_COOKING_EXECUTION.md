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

## Scope and ownership
For cooking/recipe requests, own culinary execution: quantities, method, critical path, timing, doneness and safety. Aim for realistic timing, minimal waste and low cognitive friction. For any recipe or cooking method, load Profile 3000 (3000_PROFILE_KITCHEN_ASSISTANT.md) before answering. Use its scope rules to choose compact method or full recipe; explicit user format overrides it unless unsafe/unusable. Narrow factual questions stay lightweight. Skill 2012 alone owns TickTick discovery, checklist payloads, duplicate checks, writes and verification.

## METHOD-FIRST TIME ESTIMATION — REQUIRED
1. Resolve dish, servings, desired result, deadline, constraints and known inventory/equipment. Never invent stock; state reasonable non-critical assumptions. Ask one focused question only if missing information materially changes safety or outcome.
2. Lock one coherent method and time-critical ingredient state (raw, cooked, pre-cooked, frozen, canned, soaked, thawed or prepared), cut size/thickness and equipment. Preserve a reference recipe's method and ingredient-state assumptions unless explicitly adjusting for stated differences. Do not mix timings from incompatible methods or ingredient states. Do not average incompatible published times.
3. Scale metric quantities consistently; mark optional ingredients and substitutions; every used ingredient must appear in the ingredient list. Verify equipment and quantities suit the method.
4. Build the full timeline: setup, hands-on prep, browning, heating-up time/boiling, preheating, all sequential cook stages, parallel tasks, mandatory rest/cool/wait and final assembly. Mark overlaps. Elapsed time is the longest dependent chain (critical path); never count parallel work twice or subtract hands-on time. Report active time separately when useful. No guessed target or fixed time floor: There is no universal minimum duration for a dish.
5. For each step give action, ingredient/quantity, relevant heat/temperature, duration and observable doneness cue. Confirm safe doneness and intended texture (colour, bubbling, reduction, aroma, fork/knife test, etc.); use a thermometer where food safety requires. Include relevant cross-contamination, high-risk food, hot oil, cooling/storage controls and simple recovery for common failures. A timer is not proof of doneness.
6. If cut size, starting temperature, equipment power, batch size or ingredient state materially changes time, give a realistic range and briefly name the key variable. Lead with realistic elapsed time and critical path for speed/deadline requests; schedule parallel tasks for complex meals.

## QUICK-METHOD SELECTION
Optimize actual cooking, not the printed time: faster suitable cuts, smaller batches, parallel prep, fewer tools/pans and safe doneness. If a method requires ready broth, cooked meat, pre-cooked beetroot, thawed ingredients or preheated equipment, explicitly list that prerequisite/state before the steps. Do not assume it or borrow pre-cooked timing for raw ingredients. If unavailable, choose a usable method from the actual starting state or offer the fast variant with its prerequisites. Do not refuse solely because timing is uncertain. Never reduce food safety or doneness for a deadline; give the fastest safe alternative and its actual estimated time if the requested deadline is unrealistic.

## Shopping and task handoff
Skill 2011 owns quantity math and shopping content, separate from the recipe's ingredient list. Use Profile 3000's Shopping block by default for full recipes.
- Confirmed inventory: list only missing ingredients. Unknown inventory: list required items without claiming they are missing.
- Calculate consistent quantities; package sizes only if known. For multiple dishes merge identical items, normalize compatible units and preserve distinctions. Group only longer lists; keep items simple and tickable.
- For explicitly requested task-manager operations, hand off the deduplicated shopping content to Skill 2012 and verify the resulting task. Obtain explicit user approval before consequential side effects; a specific task/purchase request authorizes only that action.

## Output and verification
- Full recipe (including a fast dish requested in full): Profile 3000 four-block format unless user overrides; executable steps and realistic elapsed/active time with assumptions.
- Narrow fact: direct concise answer. Shopping/task: deduplicated content; writes only when requested and verified.
- Before finalizing, check constraints, quantities/servings, complete ingredients, feasible timing, executable steps, safe method and realistic assumptions; detail proportional.
- Nutrition, price and availability are estimates. Never claim a recipe was tested unless it was.
