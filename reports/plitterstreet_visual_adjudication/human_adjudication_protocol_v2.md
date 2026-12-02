# Human Adjudication Protocol ? pLitterStreet Samples 13?33

## 1. Purpose

This protocol defines a consistent human review procedure for the 21 candidate samples.
AI-assisted suggestions are references only. They are not ground truth and must not
determine the human decision.

## 2. Review each sample independently

Use the original image at its original resolution and inspect the annotated bounding box.
Use zoomed crops only as supporting views. Do not decide from a crop alone when the
surrounding scene is needed to identify the object.

Record object identity, material, target eligibility, and bounding-box correctness
as separate judgments.

## 3. Allowed values

### human_object_identity
- `plastic_beverage_bottle`
- `metal_beverage_can`
- `glass_bottle`
- `other_object`
- `unidentifiable`

### human_material
- `plastic`
- `metal`
- `glass`
- `other`
- `unknown`

### target_class_eligibility
- `eligible`
- `ineligible`
- `unresolved`

### bbox_correctness
- `correct`
- `incomplete`
- `oversized`
- `misplaced`
- `missing`
- `unresolved`

### final_human_decision
- `ACCEPT`
- `REJECT`
- `HOLD_FOR_ADJUDICATION`

## 4. Decision rules

- ACCEPT only when the object is confidently identified as a target class, its material
  is consistent with that class, and its bounding box adequately covers the object.
- REJECT when the object is confidently identified as outside the target classes.
  Glass bottles are not target objects in this project.
- HOLD_FOR_ADJUDICATION when identity, material, target eligibility, or box correctness
  cannot be established confidently.
- A generic source category such as `bottle` does not prove that the object is plastic.
- Do not infer material solely from color, brightness, transparency, or reflections.
- If an object is partly occluded, judge the visible evidence carefully and record
  uncertainty rather than guessing.
- If the box is incomplete or misplaced, do not accept the annotation as final.
- Do not change the official source annotation during this review.

## 5. Required review notes

For every sample, briefly record:
- visible evidence supporting the identity decision;
- evidence supporting the material decision;
- whether the object is a project target;
- whether the box covers the visible object adequately;
- the reason for any uncertainty or hold decision.

## 6. Independence and traceability

- Review the original image before consulting the AI suggestion column.
- Keep the AI suggestion column unchanged.
- Enter the reviewer identity and review date.
- Never convert an uncertain judgment into a definite label just to complete the checklist.
- Preserve the original manifest, source annotations, and previous review files.

## 7. Current project target classes

1. Plastic beverage bottles.
2. Metal beverage cans.

Glass bottles and other waste categories are outside the current target classes.

## Version 2 clarification: unresolved bottle material

The human adjudication results use the following additional value:

- `bottle_material_unresolved`: The reviewer can recognize the object as a
  bottle, but cannot confidently determine its material (for example,
  plastic versus glass).

This value describes object identity only. It does not imply that the object
is eligible for the plastic-bottle target class.

For records with this value:
- `human_material` must remain `unknown` until material is established.
- `target_class_eligibility` must remain `unresolved`.
- `final_human_decision` must remain on hold until the required evidence
  is available.

This clarification preserves the distinction between recognizing a bottle
and confirming that it belongs to the intended plastic-bottle target class.
It does not change or reinterpret any earlier human judgment.
