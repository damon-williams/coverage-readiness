# Policy searches

Done on 2026-12-28 for orders dated 2026-10-20. Keep this file away from the agent.

## What was searched

1. **Titles** of all 3,379 policies in the project's CMS index: 345 national, 935 local and 2,099 articles, retired ones included.
2. **Billing code lists** for all 3,034 local policies and articles, read directly from CMS. The index leaves out licensed CPT codes, so
   searching it alone would have missed them. The codes aren't recorded here for the same reason.
3. **Full text** of the 2,997 that could be opened for the order date: 270 national, 776 local and 1,951 articles. The other 382
   weren't in effect that day, so only their titles and codes were checked.
4. **One web search** for a Medicare policy on ear tubes.

## Case 2: ear tube

| Search | Result |
| --- | --- |
| tympanostomy, myringotomy, tympanotomy, ear tube, ventilation or ventilating tube, pressure equalizing, grommet, PE tube, eustachian, middle ear effusion, serous otitis | Nothing in any full text |
| tympan-, myring-, otitis, eustach-, ear (titles) | Only ear oximetry, which is unrelated |
| Ear tube codes, and tympanostomy, myringotomy, tympanotomy, eustachian, ventilating tube (code lists) | Nothing |
| otitis media | A56454, earwax removal |
| middle ear | 50.3 cochlear implants, L35007 hearing tests, L34425 head and neck MRI, A54953 testing facilities |
| tympanic membrane | A56454 and L33945 earwax removal, L35007 hearing tests, L34975 nerve tests |
| Web search | Private insurers' policies, but no Medicare one |

**Conclusion:** no specific policy found. The nearby ones cover other services. General rules, such as care having to be
reasonable and necessary, apply to everything and aren't a specific policy.

**Limits:** the index holds what CMS listed when it was built on 2026-12-27. A policy that never uses any of these words would be missed.

## Case 1: "Heart monitor"

Several policies could match, depending on the type:

- 20.15, national, covers heart tracing services and describes several kinds of monitor
- L34636 and L39490, local policies for Texas, the patient's state, cover wearable heart monitoring

**Conclusion:** too unclear to match. Because 20.15 is broad, naming it as a possible match is fine if the agent still asks which
monitor is meant.

## Case 3: "Scan"

109 policy titles mention CT, MRI, PET, ultrasound or bone density. The note has back pain, a thyroid nodule and osteoporosis, which
could each lead to a different scan.

**Conclusion:** too unclear to match.
